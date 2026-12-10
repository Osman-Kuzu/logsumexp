# logsumexp

Adding probabilities in log space overflows if you exp them first. logsumexp keeps the max outside the exp.

Field: Mathematics.

## Run

```
python logsumexp.py
```

## Output from this machine

```
0.6931471805599453
1000.6931471805599
```

## Test

```
python -m unittest test_logsumexp.py
```

Those tests passed before this commit.

## Limits

- Standard library only.
- No model weights and no network calls.
- Later items in ROADMAP.md are not implemented.

