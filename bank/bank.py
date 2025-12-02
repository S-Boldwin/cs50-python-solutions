greet = input("Greetings :").lower().strip()
firstchar = greet[0]
if greet.startswith("hello"):
    print("$0")
elif firstchar=="h":
    print("$20")
else:
    print("$100")

