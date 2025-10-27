import cv2
import pytesseract
import re
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

image_path = "aadhar.png"
image = cv2.imread(image_path)

if image is None:
    print("Image not found.")
    exit()

gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
gray = cv2.bilateralFilter(gray, 11, 17, 17)
thresh = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)[1]

text = pytesseract.image_to_string(thresh, lang='eng')

name_pattern = r"\b([A-Z][a-zA-Z]+(?:\s[A-Z][a-zA-Z]+))\b"
names = re.findall(name_pattern, text)
name = names[0] if names else "Not Found"
dob_pattern = r"\b\d{2}[-/]\d{2}[-/]\d{4}\b"
dob_match = re.search(dob_pattern, text)
dob = dob_match.group() if dob_match else "Not Found"

print("Name     :", name)
print("DOB      :", dob)

