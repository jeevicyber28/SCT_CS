def caesar_encrypt(text: str, shift: int) -> str:
    """Encrypt ASCII alphabetic characters using a Caesar shift, preserving other characters."""
    if not isinstance(text, str):
        raise TypeError("text must be a string.")
    if isinstance(shift, bool) or not isinstance(shift, int):
        raise TypeError("shift must be an integer.")

    result = []
    for char in text:
        if "A" <= char <= "Z":
            result.append(chr((ord(char) - ord("A") + shift) % 26 + ord("A")))
        elif "a" <= char <= "z":
            result.append(chr((ord(char) - ord("a") + shift) % 26 + ord("a")))
        else:
            result.append(char)
    return "".join(result)


def caesar_decrypt(text: str, shift: int) -> str:
    """Decrypt a Caesar-encrypted string using the inverse shift."""
    if isinstance(shift, bool) or not isinstance(shift, int):
        raise TypeError("shift must be an integer.")
    return caesar_encrypt(text, -shift)


if __name__ == "__main__":
    print("Caesar Cipher Program")
    choice = input("Type 'e' to encrypt or 'd' to decrypt: ").strip().lower()
    message = input("Enter your message: ")
    try:
        shift = int(input("Enter shift value: ").strip())
    except ValueError:
        print("Invalid shift value. Please enter an integer.")
    else:
        if choice == "e":
            print(f"Encrypted message: {caesar_encrypt(message, shift)}")
        elif choice == "d":
            print(f"Decrypted message: {caesar_decrypt(message, shift)}")
        else:
            print("Invalid choice.")
