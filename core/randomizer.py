import random

def shuffled_indices(total_pixels: int, seed: str):
    random.seed(seed)
    indices = list(range(total_pixels))
    random.shuffle(indices)
    return indices
