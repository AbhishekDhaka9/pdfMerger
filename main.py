from pypdf import PdfWriter

merger = PdfWriter()

pdfs=[]
n=int(input("Enter the number of pdf files you want to merge: "))
for i in range(0, n):
    pdfs.append(input(f"Enter the name of the pdf {i+1}: "))

for pdf in pdfs:
    merger.append(pdf)

merger.write("merged-output.pdf")
merger.close()
