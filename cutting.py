# cutting.py

import json
import os

cutting_records = []


# Load existing data
if os.path.exists("cutting.json"):

    with open("cutting.json", "r") as file:

        cutting_records = json.load(file)


# Save data
def save_cutting_data():

    with open("cutting.json", "w") as file:

        json.dump(cutting_records, file, indent=4)


def cutting_menu():

    while True:

        print("\n===== CUTTING MENU =====")
        print("1. Add Cutting Record")
        print("2. View Cutting Data")
        print("3. Search Cutting Record")
        print("4. Delete Cutting Record")
        print("5. Back")

        choice = input("Choose option: ")

        if choice == "1":

            print("\n--- Add Cutting Record ---")

            record = {

                "Date": input("Date: "),
                "Company": input("Company/Party: "),
                "Product": input("Product Name: "),
                "Rolls Used": input("Rolls Used: "),
                "Kg/Meter": input("Kg/Meter: "),
                "Layer Length": input("Layer Length: "),
                "Colour": input("Colour: "),
                "Layer No": input("Layer No: "),
                "Pieces": input("Pieces: "),
                "Size": input("Size: "),
                "Average": input("Average per piece: "),
                "Remarks": input("Remarks: ")

            }

            cutting_records.append(record)

            save_cutting_data()

            print("Cutting Record Saved Successfully!")

        elif choice == "2":

            print("\n===== CUTTING DATA =====")

            if not cutting_records:

                print("No Cutting Records Found")

            else:

                for i, item in enumerate(cutting_records, start=1):

                    print(f"\nRecord #{i}")
                    print(f"Date         : {item['Date']}")
                    print(f"Company      : {item['Company']}")
                    print(f"Product      : {item['Product']}")
                    print(f"Rolls Used   : {item['Rolls Used']}")
                    print(f"Kg/Meter     : {item['Kg/Meter']}")
                    print(f"Layer Length : {item['Layer Length']}")
                    print(f"Colour       : {item['Colour']}")
                    print(f"Layer No     : {item['Layer No']}")
                    print(f"Pieces       : {item['Pieces']}")
                    print(f"Size         : {item['Size']}")
                    print(f"Average      : {item['Average']}")
                    print(f"Remarks      : {item['Remarks']}")

        elif choice == "3":

            product_name = input("Enter Product Name to Search: ")

            found = False

            for item in cutting_records:

                if item["Product"].lower() == product_name.lower():

                    print("\nRecord Found")
                    print(item)

                    found = True
                    break

            if not found:

                print("Record Not Found")

        elif choice == "4":

            product_name = input("Enter Product Name to Delete: ")

            found = False

            for item in cutting_records:

                if item["Product"].lower() == product_name.lower():

                    cutting_records.remove(item)

                    save_cutting_data()

                    print("Record Deleted Successfully!")

                    found = True
                    break

            if not found:

                print("Record Not Found")

        elif choice == "5":

            break

        else:

            print("Invalid choice")