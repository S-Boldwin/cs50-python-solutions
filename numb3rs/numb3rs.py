

def main():
    print(validate(input ("IPv4 Address: ")))



def validate(ip):
    try:
        parts = ip.split(".")
        if len(parts) !=4:
            return False
        for part in parts:
            if not part.isdigit():
                return False
            if part != str(int(part)):
                return False
            number = int(part)
            if 0> number or number > 255:
                return False
        return True
    except:
        return False

if __name__=="__main__":
    main()



