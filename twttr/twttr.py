vowels=["A", "E", "I", "O", "U"]
line = input("Input: ")
vowelslower=[char.lower() for char in vowels]
for char in line:
    if char in vowels:
        line = line.replace(char,"")
    if char in vowelslower:
        line = line.replace(char,"")
print(line)

