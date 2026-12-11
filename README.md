# logsumexp

`log(sum(exp(x)))` without overflowing. The max is pulled out of the exp.

```python
import logsumexp

logsumexp.logsumexp([0.0, 0.0])          # log(2) ≈ 0.6931471805599453
logsumexp.logsumexp([1000.0, 1000.0])    # 1000 + log(2)
```

`python logsumexp.py` prints:

```
0.6931471805599453
1000.6931471805599
```

## What it does

`m + log(sum(exp(x - m)))` where `m = max(xs)`. Subtracting `m` keeps every exp argument at or below 0, so `exp(1000)` never happens. A naive `log(exp(1000) + exp(1000))` overflows to infinity.

An empty list raises `ValueError`.

## Run the tests

```
python -m unittest test_logsumexp.py
```

Both numeric tests compare against `math.log(2)` shifted by the max.

## Limits

One flat list. No row-wise log-sum-exp and no streaming version that keeps a running max. Both are unchecked in `ROADMAP.md`. Standard library only.

MIT.
