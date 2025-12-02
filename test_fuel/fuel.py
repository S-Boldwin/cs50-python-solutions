from fractions import Fraction

def main():
    while True:
        try:
            fuel = Fraction(input("Fraction: "))
        except ValueError:
            pass
        except ZeroDivisionError:
            pass
        else:
                print(gauge(fuel))

                break


def convert(fraction):
    return (round(fraction * 100))


def gauge(percentage):
    while True:

        if 99<= convert(percentage) <=100:
            return("F")

        elif convert(percentage) <=1:
            return("E")
        elif convert(percentage)>100:
            continue

        else:
            return(f"{convert(percentage)}%")




if __name__ == "__main__":
    main()
