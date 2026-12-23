import torch
import torch.nn as nn

def train_with_early_stopping(model: nn.Module, train_loader: torch.utils.data.DataLoader, val_loader: torch.utils.data.DataLoader, criterion: nn.Module, optimizer: torch.optim.Optimizer, max_epochs: int, patience: int) -> dict:
    """
    Returns train_losses and val_losses as float lists, and stopped_epoch as an int.
    """
    train_losses, val_losses = [], []
    best_val_loss = float("inf")
    counter = 0
    stopped_epoch = max_epochs

    for epoch in range(1, max_epochs + 1):
        # 1. Training
        model.train()
        total, n = 0.0, 0
        for x, y in train_loader:
            optimizer.zero_grad()
            loss = criterion(model(x), y)
            loss.backward()
            optimizer.step()
            total += loss.item() 

        train_losses.append(total / len(train_loader))

        # 2. Validation (no weight updates)
        model.eval()
        total, n = 0.0, 0
        with torch.no_grad():
            for x, y in val_loader:
                loss = criterion(model(x), y)
                total += loss.item() * x.size(0)
                n += x.size(0)
        val_loss = total / n
        val_losses.append(val_loss)

        # 3. Early stopping check
        if val_loss < best_val_loss:
            best_val_loss = val_loss
            counter = 0
        else:
            counter += 1
            if counter >= patience:
                stopped_epoch = epoch
                break

    return {
        "train_losses": train_losses,
        "val_losses": val_losses,
        "stopped_epoch": stopped_epoch,
    }