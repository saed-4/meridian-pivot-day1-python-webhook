import requests

url = "http://127.0.0.1:5000/webhook/inventory"

data = {
    "sku": "SKU-1001",
    "quantity": 17
}

response = requests.post(url, json=data)

print("Status:", response.status_code)
print("Response:", response.json())