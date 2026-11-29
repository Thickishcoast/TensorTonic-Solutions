import numpy as np

def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """
    x = np.asarray(x, dtype = float) 
    s = np.sum((x - np.mean(x)) ** 2)
    ubv = s/(x.size-1)
    sd = math.sqrt(ubv)

    return {"variance": ubv, "standard_deviation": sd}
    