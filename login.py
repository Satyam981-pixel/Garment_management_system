# login.py


users = {

    "admin": "1234",
    "store": "1234",
    "cutting": "1234",
    "production": "1234",
    "dispatch": "1234"

}



def login():

    print("==============================")
    print(" Garment Management System ")
    print("==============================")


    username = input("Enter username: ")
    password = input("Enter password: ")



    if username in users and users[username] == password:

        print("Login Successful")
        print("Welcome", username)

        return username


    else:

        print("Wrong username or password")

        return None