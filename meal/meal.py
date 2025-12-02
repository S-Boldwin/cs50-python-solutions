def main():
    name= input("What time is it : ").strip()
    x = convert(name)
    if 7.00<=x<=8.00:
        print("Breakfast time")
    elif 12.00<=x<=13.00:
        print(" Lunch time")
    elif 18.00<=x<=19.00:
        print("Dinner time")
    else:
        print("Not a mealtime")



def convert(time):
    hours,minutes= time.split(':',1)
    hours = float(hours)
    minutes=float(minutes)
    return hours + (minutes/60)


if __name__ == "__main__":
    main()
