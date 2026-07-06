# from google.cloud import vision

# # Create a client
# client = vision.ImageAnnotatorClient.from_service_account_file("answercheck-474109-d7949ca9e820.json")

# # Load image
# with open("TextSample2.jpeg", "rb") as img_file:
#  content = img_file.read()

# image = vision.Image(content=content)
# response = client.text_detection(image=image)

# print(response.text_annotations[0].description)


# import requests
# r = requests.post("https://api.ocr.space/parse/image",
#     files={"file": open("TextSample2.jpeg", "rb")},
#     data={"apikey": "K89062364688957", "language": "eng"})
# print(r.json()["ParsedResults"][0]["ParsedText"])


import requests
import json

# Your OCR.Space API key
API_KEY = "K89062364688957"

# Path to the image file
file_path = "TextSample2.jpeg"

# API endpoint
url_api = "https://api.ocr.space/parse/image"

# Prepare the request
payload = {
    'apikey': API_KEY,
    'language': 'eng',
    'isOverlayRequired': False
}

with open(file_path, 'rb') as f:
    r = requests.post(url_api, files={'file': f}, data=payload)

# Parse the response
result = r.json()

# Extracted text
text = result.get('ParsedResults')[0].get('ParsedText')
print("\nExtracted Text:\n", text)
