def main():
    word = input("Input: ")
    print(shorten(word))


def shorten(word):
    words= ["A","E","I","O","U"]
    wordslower = [char.lower() for char in words]

    for char in word:
       if char in words or  char  in wordslower:
            word  = word.replace(char,"")
    return word









if __name__ == "__main__":
    main()
