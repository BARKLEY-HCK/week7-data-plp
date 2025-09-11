import requests

response = requests.get("https://www.passfab.com/products/iso-editor.html")

# if status code (200 = success)
# if status code (404 = error)
print("Status Code:", response.status_code)

print(response.text[:500])  
