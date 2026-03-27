# pip install requests
 
import requests
 
api_key = "up_umcnF4X9TTC3KzXdUPNJuQobr8UaL"  # ex: up_xxxYYYzzzAAAbbbCCC
filename = "./upstage_1.png"  # ex: ./image.png
 
url = "https://api.upstage.ai/v1/document-digitization"
headers = {"Authorization": f"Bearer {api_key}"}
files = {"document": open(filename, "rb")}
data = {"ocr": "force", "base64_encoding": "['table']", "model": "document-parse"}
response = requests.post(url, headers=headers, files=files, data=data)
 
print(response.json())