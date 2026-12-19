from pathlib import Path
from PIL import Image


def _transform_image(path: str, delta: int, output_path: str) -> str:
    """Shift RGB/RGBA or grayscale pixel channels modulo 256 and write output_path."""
    if isinstance(delta, bool) or not isinstance(delta, int):
        raise TypeError("key must be an integer.")

    with Image.open(path) as img:
        if img.mode not in ("RGB", "RGBA", "L"):
            raise ValueError(f"Unsupported image mode '{img.mode}'. Expected RGB, RGBA, or L.")

        transformed = img.copy()
        pixels = transformed.load()
        width, height = transformed.size

        for i in range(width):
            for j in range(height):
                pixel = pixels[i, j]
                if isinstance(pixel, int):
                    pixels[i, j] = (pixel + delta) % 256
                elif len(pixel) == 3:
                    r, g, b = pixel
                    pixels[i, j] = ((r + delta) % 256, (g + delta) % 256, (b + delta) % 256)
                else:
                    r, g, b, a = pixel
                    pixels[i, j] = ((r + delta) % 256, (g + delta) % 256, (b + delta) % 256, a)

        Path(output_path).parent.mkdir(parents=True, exist_ok=True)
        transformed.save(output_path)
    return output_path


def encrypt_image(path, key, output_path="encrypted.png"):
    """Encrypt an image by adding key modulo 256 to color/intensity channels."""
    saved = _transform_image(path, key, output_path)
    print(f"Encrypted image saved as {saved}")
    return saved


def decrypt_image(path, key, output_path="decrypted.png"):
    """Decrypt an image by subtracting key modulo 256 from color/intensity channels."""
    saved = _transform_image(path, -key, output_path)
    print(f"Decrypted image saved as {saved}")
    return saved


if __name__ == "__main__":
    print("1. Encrypt")
    print("2. Decrypt")

    try:
        choice = int(input("Enter choice: ").strip())
        path = input("Enter image path: ").strip()
        key = int(input("Enter key (number): ").strip())
    except ValueError:
        print("Invalid numeric input.")
    else:
        if choice == 1:
            encrypt_image(path, key)
        elif choice == 2:
            decrypt_image(path, key)
        else:
            print("Invalid choice")