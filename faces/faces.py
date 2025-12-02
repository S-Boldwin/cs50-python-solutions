def main():
    name=input("Enter a string : ")
    convert(name)
def convert(to):
   x=to.replace(":)","🙂").replace(":(","🙁")
   print(x)
main()
