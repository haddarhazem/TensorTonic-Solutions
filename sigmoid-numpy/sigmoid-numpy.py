import numpy as np

def sigmoid(x):
    """
    Vectorized sigmoid function.
    """
    # Write code here
    Array=np.asarray(x, dtype=float)
    res=1/(1+np.exp(-Array))
    return res
    pass