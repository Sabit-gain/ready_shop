import requests

response = requests.get("https://jsonplaceholder.typicode.com/posts/5")

data = response.json()

print(data["id"])
print(data["title"])
print(data["body"])