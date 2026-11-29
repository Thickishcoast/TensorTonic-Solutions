import math

def binomial_pmf_cdf(n: int, p: float, k: int) -> dict:
    """
    Returns a dictionary with pmf and cdf.
    """

    pmf = float(math_combination(n,p,k))
    cdf = float(0)
    for i in range(k + 1):
        cdf += float(math_combination(n,p,i))
    return {"pmf" : pmf, "cdf" : cdf}

def math_combination(n,p,i):

    return float(math.comb(n,i) * (p ** i)*((1 - p) **(n-i)))

    