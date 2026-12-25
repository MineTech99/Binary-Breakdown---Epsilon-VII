plaintext = input("Enter plain text: ")
plaintext = plaintext.replace(" ","")
maxrails = int(input("Enter rails: "))
length = len(plaintext)

grid = [['0' for index in range(length)] for index in range(maxrails)]

# assigning grid values

rail = 0
up = False

for i in range(length):
    if rail < maxrails and up == False:
        grid[rail][i] = plaintext[i]
        rail += 1
        if rail == maxrails:
            up = True
            rail -= 2
    elif rail >= 0 and up == True:
        grid[rail][i] = plaintext[i]
        rail -= 1
        if rail < 0:
            up = False
            rail += 2


# output
ciphertext = ""
for rail in range(maxrails):
    for col in range(length):
        if grid[rail][col] != '0':
            ciphertext += grid[rail][col]
    ciphertext += " "

print(ciphertext)

