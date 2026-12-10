"""logsumexp

Adding probabilities in log space overflows if you exp them first. logsumexp keeps the max outside the exp.

Standard library only. No network calls.
"""
import math

def logsumexp(xs):
    if not xs:
        raise ValueError("empty")
    m = max(xs)
    return m + math.log(sum(math.exp(x - m) for x in xs))

def main():
    print(logsumexp([0.0, 0.0]))
    print(logsumexp([1000.0, 1000.0]))


if __name__ == "__main__":
    main()
