from fractions import Fraction
def main():
    while True:
         try:
            fuel = Fraction(input("Fraction: "))
         except ZeroDivisionError:
             pass
         except ValueError:
             pass
         else:
            if 99 <= cal(fuel) <=100 :
                print("F")
                break
            elif cal(fuel)<=1:
                print("E")
                break
            elif cal(fuel)>100:
                continue
            else:
                print(f"{cal(fuel)}%")
                break

def cal(n):
    return int(round(n*100))

main()

