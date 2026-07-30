import requests

url = "http://127.0.0.1:8000/clothes/"

id=int(input("enter a number: "))

name=input("enter a name: ")

brand=input("enter brand: ")

category=input("enter a category: ")

size=input("enter size: ")

colour=input("enter colour: ")

price=input("enter price: ")

quantity=input("enter no of quantity: ")

data = {
    "id":id,
    "name": name,
    "brand": brand,
    "category": category,
    "size": size,
    "color": colour,
    "price": price,
    "quantity": quantity
}


response = requests.post(url, json=data)

print("Status Code:", response.status_code)
print("Response:", response.json())


# import requests

# url = "http://127.0.0.1:8000/clothes/2"

# response = requests.delete(url)

# print(response.status_code)