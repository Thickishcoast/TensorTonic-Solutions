import numpy as np

def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """
    x = np.asarray(x)
    n = len(x)
    x_mean = np.mean(x)

    s = np.sum((x - x_mean) ** 2)

    ubv = s/(n-1)

    sd = math.sqrt(ubv)

    return {"variance": ubv, "standard_deviation": sd}
    