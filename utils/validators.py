import os

def validate_png(path: str):
    if path is None or not isinstance(path, str) or path == "":
        raise ValueError("No image selected. Please select a PNG image first.")
    
    if not path.lower().endswith(".png"):
        raise ValueError("Only PNG images are supported.")
        
    if not os.path.exists(path):
        raise ValueError(f"The file at {path} does not exist.")

def capacity_check(image, payload_length):
    # Each byte of the encrypted message needs 8 pixels (1 bit per pixel)
    # Plus 8 pixels for the '11111111' delimiter
    total_bits_needed = (payload_length * 8) + 8
    max_bits_available = image.width * image.height
    
    if total_bits_needed > max_bits_available:
        max_chars = (max_bits_available - 8) // 8
        raise ValueError(
            f"Image too small. Max capacity: ~{max_chars} encrypted bytes. "
            f"Required: {payload_length} bytes."
        )
