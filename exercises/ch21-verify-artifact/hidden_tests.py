import hashlib
import pickle
import numpy as np

# ── (a) The loaded model is byte-identical in behaviour to MODEL ────────
_m = load_verified(ARTIFACT, GOOD_HASH)
_probe = np.array([[60.0, 2.40, 0.18, np.log10(20.0)]])
expect_true(np.allclose(_m.predict(_probe), MODEL.predict(_probe)),
            name="the verified-loaded model reproduces MODEL's prediction exactly")

# ── (b) Alterations ANYWHERE in the artifact are refused (not just the last byte) ──
for _i in (0, len(ARTIFACT) // 2, len(ARTIFACT) - 1):
    _bad = bytearray(ARTIFACT); _bad[_i] ^= 0x5A; _bad = bytes(_bad)
    _refused = False
    try:
        load_verified(_bad, GOOD_HASH)
    except ValueError:
        _refused = True
    expect_true(_refused, name=f"an artifact altered at byte {_i} is refused")

# ── (c) A wrong-but-valid artifact (a DIFFERENT model) is refused ───────
# The right code with the wrong model file: a real model, but not the one whose
# hash we trust. The integrity check must still refuse it.
def _train_other(seed=7, n=1500):
    rng = np.random.default_rng(seed)
    Vsh = rng.uniform(0, 1, n)
    phi = np.clip(0.30 * (1 - 0.7 * Vsh) + rng.normal(0, 0.02, n), 0.02, 0.34)
    GR = 18 * (1 - Vsh) + 135 * Vsh + rng.normal(0, 7, n)
    RHOB = 2.65 * (1 - phi) + 1.0 * phi + rng.normal(0, 0.03, n)
    NPHI = phi + 0.3 * Vsh + rng.normal(0, 0.02, n)
    RT = np.clip(0.5 / (np.clip(phi, 0.03, 1) ** 2) * np.exp(rng.normal(0, 0.3, n)), 0.2, 2000)
    from sklearn.ensemble import RandomForestRegressor
    X = np.column_stack([GR, RHOB, NPHI, np.log10(RT)])
    return RandomForestRegressor(n_estimators=60, random_state=0).fit(X, phi)

_other_blob = pickle.dumps(_train_other())
_refused = False
try:
    load_verified(_other_blob, GOOD_HASH)
except ValueError:
    _refused = True
expect_true(_refused, name="a different (wrong) model artifact is refused under the trusted hash")

# ── (d) load_verified actually DESERIALIZES the blob (not the cached MODEL) ──
# Load a DIFFERENT model with its own correct hash; the result must reproduce that
# OTHER model's predictions and DIFFER from MODEL's. A solution that returns the
# cached MODEL after the hash check passes the gate but fails here.
_other_model = _train_other()
_loaded_other = load_verified(_other_blob, hashlib.sha256(_other_blob).hexdigest())
expect_true(_loaded_other is not None,
            name="load_verified accepts an artifact paired with its OWN correct hash")
expect_true(np.allclose(_loaded_other.predict(_probe), _other_model.predict(_probe)),
            name="the loaded object is the OTHER model (load_verified deserialized the blob)",
            hint="Return pickle.loads(blob), not a cached module-level model.")
expect_true(not np.allclose(_loaded_other.predict(_probe), MODEL.predict(_probe)),
            name="the loaded object is NOT the default MODEL (a 'return MODEL' cheat fails here)")
