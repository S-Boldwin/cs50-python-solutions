import emoji
def main():
    Input = input("Input: ")
    output = emoji.emojize(Input,language="alias")
    print(f"Output: {output}")

if __name__=="__main__":
    main()
