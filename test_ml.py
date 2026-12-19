
import requests
import os

def test_ml_server():
    url = "http://127.0.0.1:8000/predict"
    # Find an image to test with
    test_image = r"C:\Users\PRATHAMESH\OneDrive\Desktop\Ai\basictest\test_image.jpg" # Guessing a path
    if not os.path.exists(test_image):
        # Try to find any jpg in the workspace
        import glob
        jpgs = glob.glob(r"C:\Users\PRATHAMESH\OneDrive\Desktop\Ai\**\*.jpg", recursive=True)
        if jpgs:
            test_image = jpgs[0]
        else:
            print("No test image found.")
            return

    print(f"Testing ML server with: {test_image}")
    files = {'file': open(test_image, 'rb')}
    try:
        response = requests.post(url, files=files)
        print(f"Status Code: {response.status_code}")
        if response.status_code == 200:
            data = response.json()
            print("Success! Detections count:", len(data.get('detections', [])))
            print("Extracted keys:", data.get('extracted', {}).keys())
        else:
            print("Error response:", response.text)
    except Exception as e:
        print(f"Connection failed: {e}")

if __name__ == "__main__":
    test_ml_server()
