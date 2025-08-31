print("Welcome to the Caesar Cipher Program!")

def caesar_cipher(text, shift_amount, mode):
    transformed_text = ""
    for character in text:
        if character.isalpha():
            base = ord('a') if character.islower() else ord('A')
            shift = shift_amount if mode == 'e' else -shift_amount
            transformed_char = chr((ord(character) - base + shift) % 26 + base)
            transformed_text += transformed_char
        else:
            transformed_text += character
    return transformed_text

def main():
    mode = input("Choose an option - 'e' to encrypt or 'd' to decrypt: ").lower()
    while mode not in ['e', 'd']:
        print("Invalid input. Please enter 'e' to encrypt or 'd' to decrypt.")
        mode = input("Choose an option - 'e' to encrypt or 'd' to decrypt: ").lower()

    user_message = input("Enter your message: ")
    try:
        shift_by = int(input("Enter the shift number: "))
    except ValueError:
        print("Invalid input. Shift must be a number.")
        return

    final_output = caesar_cipher(user_message, shift_by, mode)
    result_type = "Encrypted" if mode == 'e' else "Decrypted"
    print(f"\n{result_type} Message: {final_output}")

if __name__ == "__main__":
    main()
