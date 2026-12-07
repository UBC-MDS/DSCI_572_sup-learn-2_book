import torch
import random
import numpy as np

def set_seed(seed_value=0):
    """
    Set seed for reproducibility.
    :param seed_value: The seed value to set.
    """
    # Set Python random seed
    random.seed(seed_value)
    
    # Set NumPy seed
    np.random.seed(seed_value)
    
    # Set PyTorch seed for CPU and GPU (if available)
    torch.manual_seed(seed_value)
    if torch.cuda.is_available():
        torch.cuda.manual_seed(seed_value)
        torch.cuda.manual_seed_all(seed_value)  # For multi-GPU setups

    # Note: If using other specific hardware accelerators like MPS, 
    #       there might not be a direct method to set the seed. 
    #       PyTorch's general seed setting (torch.manual_seed) should still be used.

    # Additional settings to enhance reproducibility (may impact performance)
    torch.backends.cudnn.deterministic = True
    torch.backends.cudnn.benchmark = False

# Usage
set_seed(42)  # Replace 42 with your desired seed
