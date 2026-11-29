import numpy as np

def normalize(data: list) -> np.ndarray:
    """
    Returns a float64 matrix standardized independently by column.
    """
    arr=np.array(data)
    return (arr-arr.mean(axis=0))/arr.std(axis=0)