
def encrpt_msg(message, key):
    encrypted = ""
    for char in message:
        encrypted += chr(ord(char) + key)
    return encrypted

message = input("Enter a message to encrypt: ")
key = int(input("Enter a key (integer) for encryption: "))
encrypted_message = encrpt_msg(message, key)
print("Encrypted message:", encrypted_message)
