import string
def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):
    maxch = 6
    minch =2
    if not maxch >= len(s) >= minch :
        return False
    if not s[:2].isalpha():
        return False
    for char in s:
        if  char in string.punctuation:
            return False
    for i in range(len(s)):
        if s[i].isdigit():
            if s[i] == "0":
                return False
            if not s[i:].isdigit():
                return False
            break
    return True

main()
