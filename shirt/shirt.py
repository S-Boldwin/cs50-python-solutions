from PIL import Image,ImageOps
import sys

def main():
    if len(sys.argv) > 3:
        sys.exit("Too many command-line arguments")
    elif len(sys.argv) < 3:
        sys.exit("Too few command-line arguments")
    else:
        if get_end(1)!= get_end(2):
            sys.exit("Input and output have different extensions")
    try:
        shirt = Image.open("shirt.png")
        before = Image.open(sys.argv[1])
    except FileNotFoundError:
        sys.exit("Input does not exist")
    else:
        size = shirt.size
        before = ImageOps.fit(before,size)
        before.paste(shirt,box=(0,0),mask=shirt)
        before.save(sys.argv[2],format=None)

def get_end(i):
    if "." not  in sys.argv[i]:
        sys.exit("Invalid output")
    match endpart := sys.argv[i][sys.argv[i].index("."):].lower():
        case ".png"|".jpeg"|".jpg":
            return endpart
        case _:
            sys.exit("Invalid output")






if __name__=="__main__":
    main()

