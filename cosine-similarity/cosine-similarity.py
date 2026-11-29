import numpy as np

def cosine_similarity(a: list, b: list) -> float:
    """
    Returns the cosine similarity as a Python float.
    """
    
    num = np.dot(a,b)
    a_2 = np.linalg.norm(a)
    b_2 = np.linalg.norm(b)
    if a_2 ==0 or b_2 == 0:
        return 0.0
    return num / (a_2 * b_2)