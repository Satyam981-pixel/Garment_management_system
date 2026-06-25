# production.py

import json
import os

production_records = []


# Load existing data
if os.path.exists("production.json"):

    with open("production.json", "r") as file:

        production_records = json.load(file)


# Save data
def save_production_data():

    with open("production.json", "w") as file:

        json.dump(production_records, file, indent=4)


def production_menu():

    while True:

        print("\n===== PRODUCTION MENU =====")
        print("1. Add Production")
        print("2. View Production")
        print("3. Search Production")
        print("4. Delete Production")
        print("5. Back")

        choice = input("Choose option: ")

        if choice == "1":

            print("\n--- Add Production ---")

            production = {

                "Bundle No": input("Bundle Number: "),
                "Operator": input("Operator Name: "),
                "Task": input("Task: "),
                "Status": input("Task Complete Yes/No: ")

            }

            if production["Status"].lower() != "yes":

                production["Reason"] = input("Reason: ")

            production_records.append(production)

            save_production_data()

            print("Production Saved Successfully!")

        elif choice == "2":

            print("\n===== PRODUCTION DATA =====")

            if not production_records:

                print("No Production Records Found")

            else:

                for i, item in enumerate(production_records, start=1):

                    print(f"\nProduction #{i}")
                    print(f"Bundle No : {item['Bundle No']}")
                    print(f"Operator  : {item['Operator']}")
                    print(f"Task      : {item['Task']}")
                    print(f"Status    : {item['Status']}")

                    if "Reason" in item:
                        print(f"Reason    : {item['Reason']}")

        elif choice == "3":

            bundle_no = input("Enter Bundle Number to Search: ")

            found = False

            for item in production_records:

                if item["Bundle No"] == bundle_no:

                    print("\nRecord Found")
                    print(item)

                    found = True
                    break

            if not found:

                print("Record Not Found")

        elif choice == "4":

            bundle_no = input("Enter Bundle Number to Delete: ")

            found = False

            for item in production_records:

                if item["Bundle No"] == bundle_no:

                    production_records.remove(item)

                    save_production_data()

                    print("Record Deleted Successfully!")

                    found = True
                    break

            if not found:

                print("Record Not Found")

        elif choice == "5":

            break

        else:

            print("Invalid Choice")