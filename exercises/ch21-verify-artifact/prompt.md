## Exercise 21.3: Refuse the Wrong Artifact
Add an integrity check to the deployment: write a function that, given a model artifact (the pickled bytes) and an expected SHA-256 hash, loads the model only if the hash matches and otherwise refuses. Show it loads the correct artifact and rejects one that has been altered by a single byte. Why is "the right code with the wrong model file" a failure that ordinary tests never catch?

---

"The right code with the wrong model file" is a failure ordinary tests never
catch -- the service starts, answers requests, and quietly serves predictions
from a stale or corrupted artifact. The guard is an **integrity check**: load the
model only if its bytes match a known fingerprint.

The verified `MODEL` is embedded under a **do-not-edit** banner. Write **one
function**:

```python
def load_verified(blob, expected_sha256):
    """Return pickle.loads(blob) ONLY if its SHA-256 matches expected_sha256;
    otherwise raise ValueError."""
```

**Exact procedure:** compute `hashlib.sha256(blob).hexdigest()`. If it does not
equal `expected_sha256`, raise `ValueError`. Otherwise return `pickle.loads(blob)`.

At module level, serialize `MODEL` with `pickle.dumps`, compute its SHA-256 into
`GOOD_HASH`, and expose `ARTIFACT` (the bytes), `GOOD_HASH`, and `load_verified`.

> **Think about it:** flip a single byte of the artifact and the hash changes
> completely, so the check refuses to load it. Why is hashing the artifact a
> better guard than, say, checking the file size or the model's class name?
