import numpy as np

def mae(original, protected):
    original = np.asarray(original, dtype=float)
    protected = np.asarray(protected, dtype=float)
    if original.shape != protected.shape:
        raise ValueError("Arrays must have the same shape")
    return float(np.mean(np.abs(original - protected)))

def rmse(original, protected):
    original = np.asarray(original, dtype=float)
    protected = np.asarray(protected, dtype=float)
    if original.shape != protected.shape:
        raise ValueError("Arrays must have the same shape")
    return float(np.sqrt(np.mean((original - protected) ** 2)))
