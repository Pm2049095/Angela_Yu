alphabet= ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m",
            "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z"]

direction = input("Type 'encode' to encrypt, type 'decode' to decrypt:\n").lower()

text= input("Type your message:\n").lower()

shift = int(input("Type the shift number:\n")) % 26

def encrypt(plain_text, shift_amount):
    cipher_text = ""
    for char in plain_text:
        if char in alphabet:
            position = alphabet.index(char)
            new_position = (position + shift_amount) % 26
            cipher_text += alphabet[new_position]
        else:
            cipher_text += char
    return cipher_text
print(f"The encoded text is {encrypt(text, shift)}")

def decrypt(cipher_text, shift_amount):
    plain_text = ""
    for char in cipher_text:
        if char in alphabet:
            position = alphabet.index(char)
            new_position = (position - shift_amount) % 26
            plain_text += alphabet[new_position]
        else:
            plain_text += char
    return plain_text