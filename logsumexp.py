"""logsumexp

Adding probabilities in log space overflows if you exp them first. logsumexp keeps the max outside the exp.

Standard library only. No network calls.
"""
import math

import sys

def logsumexp(xs):
    if not xs:
        raise ValueError("empty")
    m = max(xs)
    return m + math.log(sum(math.exp(x - m) for x in xs))


class RunningLogSumExp:
    def __init__(self):
        self._max = None
        self._sum = 0.0

    def add(self, x):
        if self._max is None:
            self._max = x
            self._sum = 1.0
            return
        if x <= self._max:
            self._sum += math.exp(x - self._max)
        else:
            self._sum = self._sum * math.exp(self._max - x) + 1.0
            self._max = x

    def value(self):
        if self._max is None:
            raise ValueError("empty")
        return self._max + math.log(self._sum)


def main():
    if len(sys.argv) > 1:
        try:
            xs = [float(a) for a in sys.argv[1:]]
            print(logsumexp(xs))
        except (ValueError, IndexError):
            sys.stderr.write("usage: python logsumexp.py NUMBER ...\n")
            raise SystemExit(2)
        return

    print(logsumexp([0.0, 0.0]))
    print(logsumexp([1000.0, 1000.0]))



if __name__ == "__main__":
    main()
