from PIL import Image
from utils.validators import validate_png, capacity_check
from core.crypto import encrypt_message, derive_key
from core.randomizer import shuffled_indices

def encode_image(image_path, output_path, message, password):
    validate_png(image_path)

    with Image.open(image_path) as img:
        img = img.convert("RGB")
        key = derive_key(password)
        encrypted = encrypt_message(message, key)
        
        size_bits = format(len(encrypted), '032b')
        data_bits = ''.join(format(byte, '08b') for byte in encrypted)
        full_binary = size_bits + data_bits

        capacity_check(img, len(full_binary))

        pixels = list(img.getdata())
        indices = shuffled_indices(len(pixels), password)

        for bit_index, pixel_idx in enumerate(indices):
            if bit_index >= len(full_binary):
                break
            
            r, g, b = pixels[pixel_idx]
            r = (r & ~1) | int(full_binary[bit_index])
            pixels[pixel_idx] = (r, g, b)

        img.putdata(pixels)
        img.save(output_path, pnginfo=None)
