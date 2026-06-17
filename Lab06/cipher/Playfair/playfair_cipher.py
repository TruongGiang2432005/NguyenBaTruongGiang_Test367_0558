class PlayFairCipher:
    def __init__(self, key):
        self.matrix = self.generate_matrix(key)

    def generate_matrix(self, key):
        key = key.upper().replace("J", "I")
        alphabet = "ABCDEFGHIKLMNOPQRSTUVWXYZ"

        used = []
        for char in key:
            if char.isalpha() and char not in used:
                used.append(char)

        for char in alphabet:
            if char not in used:
                used.append(char)

        matrix = [used[i:i + 5] for i in range(0, 25, 5)]
        return matrix

    def find_position(self, char):
        if char == "J":
            char = "I"

        for row in range(5):
            for col in range(5):
                if self.matrix[row][col] == char:
                    return row, col

    def prepare_text(self, text):
        text = text.upper().replace("J", "I")
        text = ''.join(filter(str.isalpha, text))

        result = ""
        i = 0

        while i < len(text):
            a = text[i]

            if i + 1 < len(text):
                b = text[i + 1]

                if a == b:
                    result += a + "X"
                    i += 1
                else:
                    result += a + b
                    i += 2
            else:
                result += a + "X"
                i += 1

        return result

    def encrypt(self, plaintext):
        plaintext = self.prepare_text(plaintext)
        ciphertext = ""

        for i in range(0, len(plaintext), 2):
            a = plaintext[i]
            b = plaintext[i + 1]

            row1, col1 = self.find_position(a)
            row2, col2 = self.find_position(b)

            if row1 == row2:
                ciphertext += self.matrix[row1][(col1 + 1) % 5]
                ciphertext += self.matrix[row2][(col2 + 1) % 5]

            elif col1 == col2:
                ciphertext += self.matrix[(row1 + 1) % 5][col1]
                ciphertext += self.matrix[(row2 + 1) % 5][col2]

            else:
                ciphertext += self.matrix[row1][col2]
                ciphertext += self.matrix[row2][col1]

        return ciphertext

    def decrypt(self, ciphertext):
        ciphertext = ciphertext.upper()
        plaintext = ""

        for i in range(0, len(ciphertext), 2):
            a = ciphertext[i]
            b = ciphertext[i + 1]

            row1, col1 = self.find_position(a)
            row2, col2 = self.find_position(b)

            if row1 == row2:
                plaintext += self.matrix[row1][(col1 - 1) % 5]
                plaintext += self.matrix[row2][(col2 - 1) % 5]

            elif col1 == col2:
                plaintext += self.matrix[(row1 - 1) % 5][col1]
                plaintext += self.matrix[(row2 - 1) % 5][col2]

            else:
                plaintext += self.matrix[row1][col2]
                plaintext += self.matrix[row2][col1]

        return plaintext
