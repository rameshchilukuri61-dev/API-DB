import requests


url = "http://127.0.0.1:8000/register_user"


# User details
username = input("Enter username: ")
email = input("Enter email: ")
password = input("Enter password: ")

is_admin = (
    input("Enter is_admin (True/False): ")
    .strip()
    .lower()
    == "true"
)

is_active = (
    input("Enter is_active (True/False): ")
    .strip()
    .lower()
    == "true"
)


# Request data
data = {
    "username": username,
    "email": email,
    "password": password,
    "is_admin": is_admin,
    "is_active": is_active
}


# Send POST request
response = requests.post(
    url,
    json=data
)


print("\nStatus Code:", response.status_code)
print("Response:", response.text)