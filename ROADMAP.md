# logsumexp roadmap

Prepared before the code. v1 boxes are checked only after the tests pass.

## v1
- [x] Adding probabilities in log space overflows if you exp them first. logsumexp keeps the max outside the exp.
- [x] `python logsumexp.py` prints the worked example
- [x] `python -m unittest test_logsumexp.py` passes

## Later
- [ ] Log-sum-exp for a matrix row
- [x] A streaming version with a running max

## Not in this repository
- No model weights
- No network calls
- No third-party packages

