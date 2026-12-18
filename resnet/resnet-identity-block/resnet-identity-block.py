import torch

def identity_block(x: torch.Tensor, W1: torch.Tensor, W2: torch.Tensor) -> torch.Tensor:
    """
    Returns the identity residual-block output with the shape and dtype of x.
    """
    h = torch.relu(x @ W1.T)
    residual = h @ W2.T
    return torch.relu(residual + x)