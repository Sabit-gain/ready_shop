import requests

url = "https://jsonplaceholder.typicode.com/posts"

post_data = {
    "title": "Gaming Mouse",
    "body": "Price: 5000",
    "userId": 2
}

response = requests.post(url, json=post_data)

data = response.json()

print("Статус:", response.status_code)
print("Id:", data.get("id"))
print("Title:", data.get("title"))



try:
    response = requests.get("https://jsonplaceholder.typicode.com/posts/1")
    response.raise_for_status()  

    data = response.json()
    print("Title:", data.get("title"))

except requests.exceptions.RequestException as error:
    print("Произошла ошибка при выполнении запроса:", error)



url = "https://jsonplaceholder.typicode.com/posts"  
params = {
    "userId": 2,
    "id": 15
}
request = requests.get(url, params=params)

data = request.json()

print("Id:", data[0].get("id"))
print("Title:", data[0].get("title"))