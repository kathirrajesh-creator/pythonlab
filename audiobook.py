from PyPDF2 import PdfReader
import pyttsx3


print("This Text-to-Speech program will convert PDFs into audiofiles.\n")

retry=True
while retry ==True:
    try:
      document = input("Enter the name of the document you want to convert: ") + ".pdf"
      file=open(document, 'rb') 
      retry = False
    except:
      print("File not found, please check your file name.")

File_Name=input("Enter the name you want to save the audio file as: ") + ".mp3"
reader=PdfReader(file)

text =""
for pagenum in range(len(reader.pages)):
   data = reader.pages[pagenum]
   text += data.extract_text()

engine=pyttsx3.init()
engine.save_to_file(text, File_Name)
engine.runAndWait()

print("It is downloaded.")