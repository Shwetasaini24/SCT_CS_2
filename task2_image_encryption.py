from PIL import Image

def encrypt_image(input_path, output_path, key):
    img = Image.open(input_path)
    pixels = img.load()

    for i in range(img.width):
        for j in range(img.height):
            r, g, b = pixels[i, j]
            pixels[i, j] = (r ^ key, g ^ key, b ^ key)

    img.save(output_path)

def decrypt_image(input_path, output_path, key):
    encrypt_image(input_path, output_path, key)  

key = 123
encrypt_image("input.jpg", "encrypted.png", key)
decrypt_image("encrypted.png", "decrypted.jpg", key)
