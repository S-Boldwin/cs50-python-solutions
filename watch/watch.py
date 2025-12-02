
import re



def main():
    print(parse(input("HTML: ")))


def parse(s):

   line =  re.search(r'<iframe[^>]*src="https?://(?:www\.)?youtube\.com/embed/([a-zA-Z0-9_-]+)"',s)
   if line:
       video_id = line.group(1)
       return(f"https://youtu.be/{video_id}")




if __name__ == "__main__":
    main()
