from tabulate import tabulate
import csv
import sys
try:
    if len(sys.argv) <2:
        print("Too few command-line arguments")
        sys.exit(1)
    elif len(sys.argv) >2:
        print("Too many command-line arguments")
        sys.exit(1)
    if len(sys.argv)==2:
        with open(sys.argv[1],"r",encoding="utf-8") as file :
            if not sys.argv[1].endswith(".csv"):
                print("Not a Python file")
                sys.exit(1)
            else:
                reader= csv.DictReader(file)
                table=[]
                for row in reader:
                    if sys.argv[1]=="sicilian.csv":
                        table.append({
                            "Sicilian Pizza":row["Sicilian Pizza"],
                            "Small":row["Small"],
                            "Large":row["Large"],
                        })
                    elif sys.argv[1]=="regular.csv":
                         table.append({
                            "Regular Pizza":row["Regular Pizza"],
                            "Small":row["Small"],
                            "Large":row["Large"],
                        })

except FileNotFoundError:
    print("File does not exist")
    sys.exit(1)



print(tabulate(table,headers="keys",tablefmt="grid" ))
