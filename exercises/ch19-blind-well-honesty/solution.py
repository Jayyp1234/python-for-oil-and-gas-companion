import numpy as np, pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import r2_score

# ── Verified Chapter 19 well generator with per-well tool drift (do not edit) ─
ARCHIE = dict(a=0.81, m=2.0, n=2.0, Rw=0.04)
N_ESTIMATORS = 60
def _drift(rng, n, amp, w=21):
    e = np.cumsum(rng.normal(0, 1, n))
    e = pd.Series(e).rolling(w, center=True, min_periods=1).mean().values
    e = e - e.mean()
    return amp * e / (e.std() + 1e-9)
def make_well(wid, seed, top=9000.0, n=300):
    rng = np.random.default_rng(seed); depth = top + 0.5*np.arange(n)
    edges = np.sort(rng.integers(8, n-8, rng.integers(8, 13)-1)); facies = np.zeros(n, int)
    for seg, f in zip(np.split(np.arange(n), edges), rng.choice([0,1,2,3], len(edges)+1, p=[0.38,0.22,0.20,0.20])): facies[seg] = f
    Vsh = np.clip(np.where(facies==0,0.82,np.where(facies==3,0.55,0.15))+rng.normal(0,0.06,n),0,1)
    base = np.where(facies==0,0.06,np.where(facies==3,0.14,0.24)); bed_q = np.zeros(n)
    for seg in np.split(np.arange(n), edges): bed_q[seg] = rng.uniform(-0.10,0.05)
    phi = np.clip((base+bed_q)*(1-0.4*Vsh)+rng.normal(0,0.018,n),0.02,0.34)
    Sw = np.where(facies==2,rng.uniform(0.25,0.68,n),np.where(facies==1,0.88,0.95)); Sw = np.clip(Sw+rng.normal(0,0.05,n),0.12,1.0)
    gas = (facies==2)&(Sw<0.45)
    GR = 18*(1-Vsh)+135*Vsh+rng.normal(0,7,n)+_drift(rng,n,22.0)
    RHOB = (2.65+0.03*Vsh)*(1-phi)+np.where(gas,0.6,1.0)*phi+rng.normal(0,0.035,n)+_drift(rng,n,0.13)
    NPHI = phi+0.30*Vsh-np.where(gas,0.08,0.0)+rng.normal(0,0.025,n)+_drift(rng,n,0.07)
    a,m,nn,Rw = ARCHIE.values(); RT = np.clip(a*Rw/(np.clip(phi,0.03,1)**m*Sw**nn)*np.exp(rng.normal(0,0.22,n)),0.2,2000)
    return pd.DataFrame({"WELL":wid,"DEPTH":depth,"GR":GR,"RHOB":RHOB,"NPHI":NPHI,"RT":RT,"PHI_true":phi})
def feats(df):
    X = df[["GR","RHOB","NPHI","RT"]].copy(); X["RT"] = np.log10(X["RT"]); return X.values
FIELD = [make_well(f"OD-{i:03d}", seed=i, top=9000+i*30) for i in range(1, 6)]
# ── end do-not-edit ──────────────────────────────────────────────────────


def leave_one_well_out_r2(field):
    """HONEST protocol: train on the other wells, predict each held-out well in
    turn, pool the predictions, and score one porosity R2 over all of them."""
    preds, truth = [], []
    for k in range(len(field)):
        train = pd.concat([field[j] for j in range(len(field)) if j != k], ignore_index=True)
        model = RandomForestRegressor(n_estimators=N_ESTIMATORS, random_state=0).fit(feats(train), train.PHI_true)
        preds.append(model.predict(feats(field[k])))
        truth.append(field[k].PHI_true.values)
    return float(r2_score(np.concatenate(truth), np.concatenate(preds)))


def pooled_random_split_r2(field):
    """LEAKY protocol: shuffle every well's samples together, then split rows at
    random -- so a test sample's depth-neighbour can sit in the training set."""
    pool = pd.concat(field, ignore_index=True)
    Xtr, Xte, ytr, yte = train_test_split(feats(pool), pool.PHI_true.values, test_size=0.25, random_state=0)
    model = RandomForestRegressor(n_estimators=N_ESTIMATORS, random_state=0).fit(Xtr, ytr)
    return float(r2_score(yte, model.predict(Xte)))


honest_r2 = leave_one_well_out_r2(FIELD)
leaky_r2 = pooled_random_split_r2(FIELD)

print(f"honest (leave-one-well-out) porosity R2: {honest_r2:.3f}")
print(f"leaky  (pooled random split) porosity R2: {leaky_r2:.3f}")
print(f"the random split inflates the apparent R2 by {leaky_r2 - honest_r2:+.3f}")
