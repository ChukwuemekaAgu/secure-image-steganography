from PIL import Image
from core.crypto import decrypt_message, derive_key
from core.randomizer import shuffled_indices

def decode_image(image_path, password):
    with Image.open(image_path) as img:
        img = img.convert("RGB")
        pixels = list(img.getdata())
        indices = shuffled_indices(len(pixels), password)

        size_bits = ""
        for i in range(32):
            idx = indices[i]
            size_bits += str(pixels[idx][0] & 1)
        
        payload_size = int(size_bits, 2)
        total_data_bits = payload_size * 8

        data_bits = ""
        for i in range(32, 32 + total_data_bits):
            idx = indices[i]
            data_bits += str(pixels[idx][0] & 1)

        encrypted_bytes = bytes(
            int(data_bits[i:i+8], 2) for i in range(0, len(data_bits), 8)
        )

        key = derive_key(password)
        return decrypt_message(encrypted_bytes, key)
