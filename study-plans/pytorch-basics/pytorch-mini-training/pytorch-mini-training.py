import torch
import torch.nn as nn

def train_epoch(model: nn.Module, dataloader: torch.utils.data.DataLoader, criterion: nn.Module, optimizer: torch.optim.Optimizer) -> float:
    """
    Returns the mean batch loss as a Python float.
    """
    ls=[]
    model=model.train()
    for X,y in dataloader:
        pred=model(X)
        loss=criterion(pred,y)
        optimizer.zero_grad()
        loss.backward()
        optimizer.step()
        ls.append(loss.item())
    return sum(ls)/len(ls)