## input key and plaintext
key = int(input("Enter encryption key: "))
plaintext = input("Enter plaintext: ")

key = key % 26
length = len(plaintext)
ciphertext = [0 for index in range(length)]

for i in range(length):
    ciphertext[i] = ord(plaintext[i]) + key
    if plaintext[i].isupper() and ciphertext[i] > ord('Z'):
        ciphertext[i] -= 26
    elif plaintext[i].islower() and ciphertext[i] > ord('z'):
        ciphertext[i] -= 26

for i in range(length):
    ciphertext[i] = chr(ciphertext[i])

result = ''.join(ciphertext)
print(result)