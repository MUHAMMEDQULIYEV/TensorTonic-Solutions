import numpy as np

def jacobian_network_layer(W: list, b: list, x: list) -> dict:
    """
    Returns layer values and analytical and numerical Jacobians.
    """
    W=np.asarray(W,dtype=np.float64)
    b=np.asarray(b,dtype=np.float64)
    x=np.asarray(x,dtype=np.float64)
    z=W@x+b
    sig=1/(1+np.exp(-z))
    analytical_jacobian = (sig * (1 - sig))[:, None] * W
    eps = 1e-5
    n = x.shape[0]
    numerical_jacobian = np.zeros((z.shape[0], n))
    for j in range(n):
       x_plus = x.copy()
       x_plus[j] += eps
       x_minus = x.copy()
       x_minus[j] -= eps
       a_plus  = 1 / (1 + np.exp(-(W @ x_plus + b)))
       a_minus = 1 / (1 + np.exp(-(W @ x_minus + b)))
       numerical_jacobian[:, j] = (a_plus - a_minus) / (2 * eps)
    return {
        "z": z,
        "f": sig,
        "analytical_jacobian": analytical_jacobian,
        "numerical_jacobian": numerical_jacobian,
    }
        