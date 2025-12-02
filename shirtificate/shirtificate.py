from fpdf import FPDF

def main():
    name = input("Name: ")
    pdf = FPDF(orientation = "p",unit = "mm",format = "A4")
    pdf.add_page()
    pdf.set_font("Helvetica",style = "B",size = 16)
    pdf.cell(60,10,"CS50 Shirtificate" , align = "C")
    pdf.image("shirt.png",x=30,y=50,w=150)
    pdf.set_text_color(255,255,255)
    pdf.set_font("Helvetica",style = "B",size= 24)
    pdf.text(60,140, txt = f"{name} took CS50")
    pdf.output("shirtificate.pdf")

if __name__ == "__main__":
    main()



