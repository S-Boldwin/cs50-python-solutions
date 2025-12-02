import sys
import csv
try:
    if len(sys.argv) <3:
        print("Too few command-line arguments")
        sys.exit(1)
    elif len(sys.argv) >3:
        print("Too many command-line arguments")
        sys.exit(1)
    else:
        with open(sys.argv[1],encoding="utf-8") as file1 , open(sys.argv[2],"w",encoding="utf-8")as file2:
            fieldnames = ["first","last","house"]
            reader = csv.DictReader(file1)
            writers = csv.DictWriter(file2,fieldnames=fieldnames)
            writer.writeheader()

            for row in reader:
                last,first = row["name"].split(",")

                writer.writerow({
                    "first":first.strip(),
                    "last":last.strip(),
                    "house":row["house"].strip(),
                })
except FileNotFoundError:
    print(f"Could not read {sys.argv[1]}")
    sys.exit(1)
