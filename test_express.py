
import requests
import os

def test_express_server():
    url = "http://localhost:3000/api/extract"
    # Find an image to test with
    import glob
    jpgs = glob.glob(r"C:\Users\PRATHAMESH\OneDrive\Desktop\Ai\**\*.jpg", recursive=True)
    if not jpgs:
        print("No test image found.")
        return
    test_image = jpgs[0]

    print(f"Testing Express server with: {test_image}")
    files = {'image': open(test_image, 'rb')}
    try:
        response = requests.post(url, files=files)
        print(f"Status Code: {response.status_code}")
        print("Response:", response.text)
    except Exception as e:
        print(f"Connection failed: {e}")

if __name__ == "__main__":
    test_express_server()
