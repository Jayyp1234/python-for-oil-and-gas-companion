import hashlib
import pickle

# ── The verifier exists ─────────────────────────────────────────────────
expect_true(callable(load_verified), name="load_verified is a function")

# ── The correct artifact loads and predicts ────────────────────────────
_m = load_verified(ARTIFACT, GOOD_HASH)
expect_true(_m is not None and hasattr(_m, "predict"),
            name="the correct artifact loads into a usable model")

# ── GOOD_HASH really is the artifact's SHA-256 ──────────────────────────
expect_true(GOOD_HASH == hashlib.sha256(ARTIFACT).hexdigest(),
            name="GOOD_HASH is the SHA-256 of the artifact bytes")

# ── A one-byte change is refused ────────────────────────────────────────
_altered = ARTIFACT[:-1] + bytes([ARTIFACT[-1] ^ 1])
_raised = False
try:
    load_verified(_altered, GOOD_HASH)
except ValueError:
    _raised = True
expect_true(_raised, name="a one-byte-altered artifact is refused with ValueError")
