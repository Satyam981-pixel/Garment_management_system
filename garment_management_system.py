# Garment Management System


users = {
    "admin": "1234",
    "store": "1234",
    "cutting": "1234",
    "production": "1234",
    "dispatch": "1234"
}


kapada_list = []
materials_list = []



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




def store_menu():


    while True:


        print("\n===== STORE MENU =====")

        print("1. Add Kapada")
        print("2. Add Material")
        print("3. View Store Data")
        print("4. Back")


        choice = input("Choose option: ")




        if choice == "1":


            print("\n--- Add Kapada ---")


            kapada = {


                "Type": input("Type: "),

                "Client": input("Client/Party: "),

                "Vendor": input("Vendor: "),

                "Quantity": input("Quantity (Roll/kg/meter): "),

                "Color": input("Color: ")

            }


            kapada_list.append(kapada)


            print("Kapada added successfully")





        elif choice == "2":


            print("\n--- Add Material ---")


            material = {


                "Type": input("Material Type: "),

                "Party": input("Party: "),

                "Quantity": input("Quantity: "),

                "Color": input("Color: "),

                "Transaction": input("Sales/Purchase Return: ")

            }


            materials_list.append(material)


            print("Material added successfully")






        elif choice == "3":


            print("\n===== KAPADA =====")

            for item in kapada_list:

                print(item)



            print("\n===== MATERIALS =====")


            for item in materials_list:

                print(item)







        elif choice == "4":


            break






        else:


            print("Invalid option")







user = login()



if user:


    while True:


        print("\n===== MAIN MENU =====")


        print("1. Store")

        print("2. Cutting")

        print("3. Production")

        print("4. Dispatch")

        print("5. Exit")



        choice = input("Choose option: ")




        if choice == "1":


            store_menu()





        elif choice == "2":


            print("Cutting section coming soon")





        elif choice == "3":


            print("Production section coming soon")





        elif choice == "4":


            print("Dispatch section coming soon")





        elif choice == "5":


            print("System closed")

            break





        else:


            print("Invalid choice")