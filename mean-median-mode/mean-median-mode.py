from collections import Counter
import numpy as np

def mean_median_mode(x: list) -> dict:
    """
    Returns a dictionary with mean, median, and mode.
    """
    x = sorted(x)
    A = sum(x)/len(x)
    
    if len(x) % 2 != 0:
        B = x[len(x)//2]
    else:
        B = (x[len(x)//2] + x[len(x)//2 - 1])/2

    C = Counter(x)
    most_freq, highest_count = C.most_common(1)[0]
    
        
    return {"mean": A, "median" : B, "mode": most_freq}
            