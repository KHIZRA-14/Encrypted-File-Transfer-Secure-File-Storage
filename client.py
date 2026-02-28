import requests

SERVER_URL = "https://127.0.0.1:5000"

def upload_file(filepath):
    with open(filepath, "rb") as f:
        files = {"file": f}
        response = requests.post(SERVER_URL + "/upload", files=files, verify=False)
        print(response.json())

def download_file(filename):
    response = requests.get(SERVER_URL + "/download/" + filename, verify=False)
    with open("downloaded_" + filename, "wb") as f:
        f.write(response.content)
    print("File downloaded securely")

if __name__ == "__main__":
    upload_file("test.txt")
    download_file("test.txt")