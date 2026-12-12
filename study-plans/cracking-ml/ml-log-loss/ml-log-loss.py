import numpy as np

def log_loss(y_true: list, y_pred: list, eps: float = 1e-15) -> float:
    """
    Returns the mean binary log loss.
    """
    y_true = np.asarray(y_true, dtype=np.float64)
    y_pred = np.clip(np.asarray(y_pred, dtype=np.float64), eps, 1 - eps)
    loss = -np.mean(y_true * np.log(y_pred) + (1 - y_true) * np.log(1 - y_pred))
    return float(loss)