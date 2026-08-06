import requests


url = "http://127.0.0.1:8000/login"


# Login details
email = input("Enter email: ")
password = input("Enter password: ")


data = {
    "email": email,
    "password": password
}


# Send login request
response = requests.post(
    url,
    json=data
)


print("\nStatus Code:", response.status_code)


try:

    result = response.json()

    # Error
    if "error" in result:

        print("Error:", result["error"])


    # Login successful
    else:

        print(result["message"])


        # Admin check
        if result.get("is_admin"):

            print("\n========== CLOTHES DATA ==========")

            clothes = result.get("clothes", [])


            # No clothes
            if not clothes:

                print("No clothes available")


            # Display clothes
            else:

                for cloth in clothes:

                    print("\n--------------------------")

                    print("ID       :", cloth["id"])
                    print("Name     :", cloth["name"])
                    print("Brand    :", cloth["brand"])
                    print("Category :", cloth["category"])
                    print("Size     :", cloth["size"])
                    print("Color    :", cloth["color"])
                    print("Price    :", cloth["price"])
                    print("Quantity :", cloth["quantity"])

                print("--------------------------")


        # Normal user
        else:

            print("You are a normal user.")
            print("Clothes data is only available for admin.")


except requests.exceptions.JSONDecodeError:

    print("Server did not return JSON.")
    print(response.text)