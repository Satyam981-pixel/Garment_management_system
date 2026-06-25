# store.py

import json
import os

kapada_list = []
materials_list = []


# Load data from JSON file when program starts
if os.path.exists("store.json"):

    with open("store.json", "r") as file:

        data = json.load(file)

        kapada_list = data.get("kapada", [])
        materials_list = data.get("materials", [])


# Save data to JSON file
def save_store_data():

    data = {
        "kapada": kapada_list,
        "materials": materials_list
    }

    with open("store.json", "w") as file:

        json.dump(data, file, indent=4)


def store_menu():

    while True:

        print("\n===== STORE MENU =====")
        print("1. Add Kapada")
        print("2. Add Material")
        print("3. View Store Data")
        print("4. Search Store Data")
        print("5. Delete Store Data")
        print("6. Back")

        choice = input("Choose option: ")

        if choice == "1":

            print("\n--- Add Kapada ---")

            kapada = {
                "Type": input("Type: "),
                "Client": input("Client/Party: "),
                "Vendor": input("Vendor: "),
                "Quantity": input("Quantity: "),
                "Color": input("Color: ")
            }

            kapada_list.append(kapada)

            save_store_data()

            print("Kapada Added Successfully")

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

            save_store_data()

            print("Material Added Successfully")

        elif choice == "3":

            print("\n===== KAPADA DATA =====")

            if not kapada_list:
                print("No Kapada Records Found")
            else:
                for item in kapada_list:
                    print(item)

            print("\n===== MATERIAL DATA =====")

            if not materials_list:
                print("No Material Records Found")
            else:
                for item in materials_list:
                    print(item)

        elif choice == "4":

            search_type = input("Enter Type to Search: ")

            found = False

            for item in kapada_list:

                if item["Type"].lower() == search_type.lower():

                    print("\nKapada Record Found")
                    print(item)

                    found = True

            for item in materials_list:

                if item["Type"].lower() == search_type.lower():

                    print("\nMaterial Record Found")
                    print(item)

                    found = True

            if not found:
                print("Record Not Found")

        elif choice == "5":

            search_type = input("Enter Type to Delete: ")

            found = False

            for item in kapada_list:

                if item["Type"].lower() == search_type.lower():

                    kapada_list.remove(item)

                    save_store_data()

                    print("Kapada Record Deleted")

                    found = True

                    break

            if not found:

                for item in materials_list:

                    if item["Type"].lower() == search_type.lower():

                        materials_list.remove(item)

                        save_store_data()

                        print("Material Record Deleted")

                        found = True

                        break

            if not found:
                print("Record Not Found")

        elif choice == "6":

            break

        else:

            print("Invalid choice")