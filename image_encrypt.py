from PIL import Image
def process_image(input_image, output_image, key):
    img = Image.open(input_image)
    pixels = img.load()

    width, height = img.size

    for x in range(width):
        for y in range(height):
            r, g, b = pixels[x, y]

            pixels[x, y] = (
                r ^ key,
                g ^ key,
                b ^ key
            )

    img.save(output_image)
    print(f"[+] Output saved as {output_image}")

print("=" * 40)
print("     Image Encryption Tool")
print("=" * 40)

image_path = input("Enter image path: ")

try:
    key = int(input("Enter secret key (0-255): "))
except ValueError:
    print("Key must be a number")
    exit()

mode = input("Type 'e' for Encrypt or 'd' for Decrypt: ").lower()

if mode == 'e':
    process_image(image_path, "encrypted_image.png", key)
elif mode == 'd':
    process_image(image_path, "decrypted_image.png", key)
else:
    print("Invalid choice")

