import inflect
def main():
    p=inflect.engine()
    names=[]
    try:
        while True:
            name = input("Name: ")
            names.append(name)
    except EOFError:
        exit
    word = p.join(names)
    print(f"Adieu, adieu, to {word}")

main()




