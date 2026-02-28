def caesar_encrypt(text, shift):
    result = ""
    for ch in text:
        # For lowercase letters
        if ch.islower():
            new_char = chr((ord(ch) - ord('a') + shift) % 26 + ord('a'))
            result += new_char
      # For uppercase letters
        elif ch.isupper():
             new_char = chr((ord(ch) - ord('A') + shift) % 26 + ord('A'))
             result += new_char
        # For spaces and special characters
        else:
            result += ch

    return result
def caesar_decrypt(ciphertext, shift):
    result = ""

    for ch in ciphertext:
        if ch.islower():
            new_char = chr((ord(ch) - ord('a') - shift) % 26 + ord('a'))
            result += new_char

        elif ch.isupper():
            new_char = chr((ord(ch) - ord('A') - shift) % 26 + ord('A'))
            result += new_char

        else:
            result += ch

    return result


# Example usage
text = input("Enter a message: ")
shift = int(input("Enter shift value: "))

encrypted = caesar_encrypt(text, shift)
print("Encrypted text:", encrypted)

decrypted = caesar_decrypt(encrypted, shift)
print("Decrypted text:", decrypted)
