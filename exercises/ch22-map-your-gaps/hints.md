# Hints

## Hint 1

Readiness is just the fraction of a role's required chapters you have done:
```python
done = set(completed)
have = [c for c in required if c in done]
pct = round(100 * len(have) / len(required), 1)
```
Score over `required`, not over `completed` -- finishing chapters a role does not
need should not raise its readiness.

## Hint 2

The gaps are the required chapters you have not done, kept in order so the to-do
list reads sensibly:
```python
gaps = [c for c in required if c not in done]
```

## Hint 3

Define the fourth role and run it:
```python
DRILLING = [2, 3, 4, 5, 9, 13, 14]
drilling = readiness(MY_CHAPTERS, DRILLING)   # {'pct': 85.7, 'gaps': [14]}
```
With `MY_CHAPTERS` you are one chapter -- drilling analytics (14) -- from the
Drilling role. That single chapter closes this role's gap entirely but does
nothing for, say, the ML role, which is the point: a gap map turns "learn more"
into "learn chapter 14 next."
