import random


def main():
    score = 0
    level=get_level()
    for _ in range(10):
        problems =0
        x = generate_integer(level)
        y = generate_integer(level)
        while problems <3:
            try:
                answer = int(input(f"{x} + {y} = "))
                if answer == x+y:
                    score +=1
                    break
                else:
                    print("EEE")
                    problems +=1
            except ValueError:
                print("EEE")
                problems +=1
        if problems == 3:
            print(f"{x} + {y} = {x+y}")
    print(f"score = {score}")




def get_level():
    while True:
        try:
            level=int(input("Level: "))
            if level in [1,2,3]:
                return level
        except ValueError:
            pass




def generate_integer(level):
    if level==1:
        return random.randint(0,9)
    elif level ==2:
        return random.randint(10,99)
    elif level ==3:
        return random.randint(100,999)

if __name__ == "__main__":
    main()
