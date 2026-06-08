import numpy as np
from sklearn.ensemble import RandomForestRegressor


# ── Verified Chapter 21 porosity model (do not edit) ─────────────────────
def train_model(seed=0, n=1500):
    rng = np.random.default_rng(seed)
    Vsh = rng.uniform(0, 1, n)
    phi = np.clip(0.30 * (1 - 0.7 * Vsh) + rng.normal(0, 0.02, n), 0.02, 0.34)
    GR = 18 * (1 - Vsh) + 135 * Vsh + rng.normal(0, 7, n)
    RHOB = 2.65 * (1 - phi) + 1.0 * phi + rng.normal(0, 0.03, n)
    NPHI = phi + 0.3 * Vsh + rng.normal(0, 0.02, n)
    RT = np.clip(0.5 / (np.clip(phi, 0.03, 1) ** 2) * np.exp(rng.normal(0, 0.3, n)), 0.2, 2000)
    X = np.column_stack([GR, RHOB, NPHI, np.log10(RT)])
    return RandomForestRegressor(n_estimators=60, random_state=0).fit(X, phi)


MODEL = train_model()
# ── end do-not-edit ───────────────────────────────────────────
import pickle
import hashlib


def load_verified(blob, expected_sha256):
    """Load the model ONLY if its bytes match the expected fingerprint."""
    if hashlib.sha256(blob).hexdigest() != expected_sha256:
        raise ValueError("artifact hash mismatch -- refusing to load")
    return pickle.loads(blob)


ARTIFACT = pickle.dumps(MODEL)
GOOD_HASH = hashlib.sha256(ARTIFACT).hexdigest()

_m = load_verified(ARTIFACT, GOOD_HASH)
print("correct artifact loaded:", _m is not None)
try:
    load_verified(ARTIFACT[:-1] + bytes([ARTIFACT[-1] ^ 1]), GOOD_HASH)
except ValueError as e:
    print("altered artifact refused:", e)
