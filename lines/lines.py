import sys

try:
    if len(sys.argv) <2:
        print("Too few command-line arguments")
        sys.exit(1)
    elif len(sys.argv) >2:
        print("Too many command-line arguments")
        sys.exit(1)
    elif len(sys.argv) == 2:
        with open(sys.argv[1],"r") as file:
            reader = file.readlines()
            count = 0
            in_docstring = False
            if not sys.argv[1].endswith(".py"):
                print("Not a Python file")
                sys.exit(1)
            for line in reader:
                if line.lstrip().startswith("#"):
                    continue
                elif line.strip().startswith("'''") or line.strip().startswith('"""'):
                    if not in_docstring:
                        in_docstring=True
                    else:
                        in_docstring = False
                    continue
                if in_docstring:
                    continue
                elif line.strip()=="":
                    continue
                else:
                    count +=1
            print(count)
except FileNotFoundError:
    print("File does not exist")
    sys.exit(1)
