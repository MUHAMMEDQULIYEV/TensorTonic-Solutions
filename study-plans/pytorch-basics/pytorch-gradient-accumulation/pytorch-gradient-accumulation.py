import torch

def gradient_accumulation(w_init: torch.Tensor, micro_batches: list, lr: float, accum_steps: int) -> tuple[torch.Tensor, torch.Tensor]:
    """
    Returns (final_weights, last_mean_gradient) as float32 tensors.
    """
    w = w_init.detach().clone().requires_grad_(True)
    avg_grad = torch.zeros_like(w)

    for i, (x, t) in enumerate(micro_batches):
        
        loss = (torch.dot(w, x) - t) ** 2
        loss.backward()                      

        if (i + 1) % accum_steps == 0:
            avg_grad = w.grad / accum_steps
            with torch.no_grad():
                w -= lr * avg_grad          
            w.grad.zero_()                  

    return w.detach(), avg_grad.detach()