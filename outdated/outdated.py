import re
months = [
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December"
]
# dates=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,23,24,25,26,27,28,29,30,31]
while True:
    try:
        x = input("Date: ")
        month,date,year = re.split(r"/, ?",x)
        date = int(date)
        year = int(year)
        if 1>date or date>31:
            continue
        elif 1<=date<=31:
            if month.isdigit():
                month = int(month)
                print(f"{year}-{month:02}-{date:02}")
                break
            else:

                outdate= months.index(month) + 1
                print(f"{year}-{outdate:02}-{date:02}")
                break
    except ValueError:
        pass


