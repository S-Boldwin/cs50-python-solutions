list = {}

while True:
    try:
        item = input()
    except EOFError:
        break
    except KeyError:
        pass
    else:
        list[item]= list.get(item,0)+1
sort = {item : list[item] for item in sorted(list)}
capital = { item.upper():item for item in sort}
for item in capital:
    print(f"{sort[capital[item]]} {item}")
