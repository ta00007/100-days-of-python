print(".....ENTER THE WORD YOU WANT TO DECRYPT.....")
word = input("Enter the word: ")
shift = int(input("Enter the shift value: "))
def decrypt(word,shift):
    encrypted_word = ""
    encrypted_char = ''
    for char in word:
        char_code = ((ord(char) - 97 + shift) % 26) + 97
        encrypted_char = chr(char_code)
        encrypted_word += encrypted_char
    return encrypted_word

print(decrypt(word,shift))
