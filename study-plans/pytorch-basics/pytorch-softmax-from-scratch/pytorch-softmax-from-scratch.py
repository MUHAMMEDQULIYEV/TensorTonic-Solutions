import torch

def softmax(logits: torch.Tensor) -> torch.Tensor:
    """
    Returns a float32 probability tensor with the same shape as logits.
    """
    x = logits.to(torch.float32)
    m = x.max(dim=-1, keepdim=True).values      # per-row max for stability
    e = torch.exp(x - m)
    return e / e.sum(dim=-1, keepdim=True)