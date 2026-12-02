import numpy as np

def contrastive_loss(a: list, b: list, y: list, margin: float = 1.0, reduction: str = "mean") -> float:
    """
    Returns the loss as a float.
    """
    # Write code here

    na = np.array(a)
    nb = np.array(b)
    ny = np.array(y)

    
    if na.ndim == 1 or nb.ndim == 1:
        d = np.linalg.norm(na - nb)
    else:
        d = np.linalg.norm(na - nb, axis=1)

    l = ny* d**2 + (1-ny) * np.maximum(0, margin - d)**2

    if reduction == 'mean':
        ans = np.mean(l)
    else:
        ans = np.sum(l)
    
    return float(ans)