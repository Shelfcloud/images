''' Basaal programma met foutafvanger'''

from PIL import Image

img = Image.open("D:\Python files\NHA-cursus\Les 6 python\huiswerk 6b JPEG.jpg")
img.show()

a = 5
b = 0
try:
    c = a / b  # Deling door nul veroorzaakt een fout
    print(f"De uitkomst is {c}")
except ZeroDivisionError as error:
    raise # ZeroDivisionError("Je kunt niet door nul delen.\n") from error

