import re

def main():
    print(convert(input("Hours: ")))

def convert(s):
    match = re.search(r"^(\d{1,2})(?::(\d{2}))? (AM|PM) to (\d{1,2})(?::(\d{2}))? (AM|PM)$", s)
    if not match:
        raise ValueError("Invalid format")

    h1, m1, mer1, h2, m2, mer2 = match.groups()

    h1 = int(h1)
    m1 = int(m1) if m1 else 0
    h2 = int(h2)
    m2 = int(m2) if m2 else 0

    if not (1 <= h1 <= 12 and 0 <= m1 < 60 and 1 <= h2 <= 12 and 0 <= m2 < 60):
        raise ValueError("Invalid time")

    h1 = to_24(h1, mer1)
    h2 = to_24(h2, mer2)

    return f"{h1:02}:{m1:02} to {h2:02}:{m2:02}"

def to_24(hour, mer):
    if mer == "AM":
        return 0 if hour == 12 else hour
    else:  # PM
        return hour if hour == 12 else hour + 12

if __name__ == "__main__":
    main()
