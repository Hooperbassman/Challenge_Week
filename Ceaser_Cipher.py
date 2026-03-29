def caesar_cipher(text, shift):
    result = ""

    for char in text:
        if char.isalpha():
            if char.isupper():
                start = ord('A')
            else:
                start = ord('a')

            shifted = (ord(char) - start + shift) % 26 + start
            result += chr(shifted)
        else:
            result += char

    return result


user_text = input("Enter text to encrypt: ")
user_shift = int(input("Enter shift value: "))

encrypted = caesar_cipher(user_text, user_shift)
print("Encrypted text:", encrypted)