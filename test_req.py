import requests
import json
import os

url = "http://localhost:3000/api/extract"

# using a test image from the dataset
image_path = r"C:\Users\PRATHAMESH\OneDrive\Desktop\Ai\Dataset\test\images"
images = os.listdir(image_path)
if len(images) > 0:
    test_img = os.path.join(image_path, images[0])
    with open(test_img, "rb") as f:
        files = {"image": (images[0], f, "image/jpeg")}
        response = requests.post(url, files=files)
        print("Status code:", response.status_code)
        print("Response JSON:", response.text)
else:
    print("No test images found")
