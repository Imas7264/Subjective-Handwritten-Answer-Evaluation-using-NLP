import cv2
import pytesseract
import easyocr

reader = easyocr.Reader(['en'])
result = reader.readtext("TextSample.png", detail=0)
text = ''

for i in result:
 text = text +' '+ i

print(text)