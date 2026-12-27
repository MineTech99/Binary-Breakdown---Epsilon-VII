def _rail_pattern(length, maxrails):
    if maxrails < 1:
        raise ValueError("The number of rails must be at least 1")

    pattern = []
    rail = 0
    direction = 1
    for _ in range(length):
        pattern.append(rail)
        if maxrails > 1:
            if rail == 0:
                direction = 1
            elif rail == maxrails - 1:
                direction = -1
            rail += direction
    print(pattern)
    return pattern


def encrypt(plaintext, maxrails):
    pattern = _rail_pattern(len(plaintext), maxrails)
    rails = []
    for _ in range(maxrails):
        rails.append([])
    print(rails)
    for index in range(len(plaintext)):
        rail = pattern[index]
        rails[rail].append(plaintext[index])
    print(rails)
    ciphertext_characters = []
    for rail in rails:
        for character in rail:
            ciphertext_characters.append(character)

    return "".join(ciphertext_characters)


def decrypt(ciphertext, maxrails):
    pattern = _rail_pattern(len(ciphertext), maxrails)
    rail_counts = []
    for _ in range(maxrails):
        rail_counts.append(0)

    for rail in pattern:
        rail_counts[rail] += 1

    rails = []
    start = 0
    for count in rail_counts:
        rail_characters = []
        for index in range(start, start + count):
            rail_characters.append(ciphertext[index])
        rails.append(rail_characters)
        start += count

    rail_positions = []
    for _ in range(maxrails):
        rail_positions.append(0)

    plaintext_characters = []
    for rail in pattern:
        position = rail_positions[rail]
        plaintext_characters.append(rails[rail][position])
        rail_positions[rail] += 1

    return "".join(plaintext_characters)


if __name__ == "__main__":
    plaintext = input("Enter plain text: ")
    maxrails = int(input("Enter rails: "))
    choice = input("Enter '0' to encrypt or '1' to decrypt: ")
    if choice == '0':
        print(encrypt(plaintext, maxrails))
    elif choice == '1':
        print(decrypt(plaintext, maxrails))