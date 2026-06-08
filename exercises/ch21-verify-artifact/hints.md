# Hints

## Hint 1

A SHA-256 fingerprint changes completely if even one byte of the input changes,
so comparing it is an all-or-nothing integrity check:
```python
import hashlib
if hashlib.sha256(blob).hexdigest() != expected_sha256:
    raise ValueError("artifact hash mismatch -- refusing to load")
```

## Hint 2

Only after the fingerprint matches do you trust the bytes enough to unpickle them:
```python
return pickle.loads(blob)
```
(Order matters: never unpickle first and check later -- unpickling is what you are
trying to gate.)

## Hint 3

Compute the trusted hash once, from the artifact you built:
```python
ARTIFACT = pickle.dumps(MODEL)
GOOD_HASH = hashlib.sha256(ARTIFACT).hexdigest()
```
A one-byte flip, a truncation, or an entirely different model all fail the check,
because the hash depends on every byte -- which file size or class name would not.
That is how you catch "right code, wrong model file," the failure that starts
cleanly and serves wrong answers forever.
