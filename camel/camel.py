text = input("Enter a string in camel case : ")
words=[]
current_word=""
lowercase=[]
for char in text:
    if char.isupper() and current_word:
        words.append(current_word)
        current_word=char
    else:
        current_word += char
words.append(current_word)
for i in words:
    lowercase.append(i.lower())
print("_".join(lowercase))
