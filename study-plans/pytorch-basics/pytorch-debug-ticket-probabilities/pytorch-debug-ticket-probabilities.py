import torch

def ticket_probabilities(logits: torch.Tensor) -> torch.Tensor:
    """
    Returns department probabilities for each ticket.
    """
    weights_max=torch.amax(logits,dim=1,keepdim=True)
    total=logits-weights_max
    weights = torch.exp(total)

    totals = weights.sum(dim=1, keepdim=True)
    return weights / totals
