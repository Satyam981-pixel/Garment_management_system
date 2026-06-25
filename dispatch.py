import json

dispatch_records = []

# ---------- LOAD DATA ----------
def load_data():
    global dispatch_records
    try:
        with open("dispatch.json", "r") as f:
            dispatch_records = json.load(f)
    except:
        dispatch_records = []

# ---------- SAVE DATA ----------
def save_data():
    with open("dispatch.json", "w") as f:
        json.dump(dispatch_records, f, indent=4)

# ---------- MENU ----------
def dispatch_menu():

    while True:

        print("\n===== DISPATCH MENU =====")
        print("1. Add Dispatch Process")
        print("2. View Dispatch Data")
        print("3. Search Dispatch")
        print("4. Delete Dispatch")
        print("5. Back")

        choice = input("Choose option: ")

        # -------- ADD --------
        if choice == "1":

            print("\n--- Add Dispatch ---")

            dispatch = {
                "Product": input("Product Name: "),
                "Process": input("Process (Washing/Printing/Embroidery/etc): "),
                "Quantity": input("Quantity: "),
                "Status": input("Status: ")
            }

            dispatch_records.append(dispatch)
            save_data()

            print("Dispatch Process Added Successfully!")

        # -------- VIEW --------
        elif choice == "2":

            print("\n===== DISPATCH DATA =====")

            if not dispatch_records:
                print("No Dispatch Records Found")

            else:
                for i, item in enumerate(dispatch_records, start=1):

                    print(f"\nDispatch #{i}")
                    print(f"Product : {item['Product']}")
                    print(f"Process : {item['Process']}")
                    print(f"Quantity: {item['Quantity']}")
                    print(f"Status  : {item['Status']}")

        # -------- SEARCH --------
        elif choice == "3":

            product_name = input("Enter Product Name to Search: ")

            found = False

            for item in dispatch_records:

                if item["Product"].lower() == product_name.lower():

                    print("\nRecord Found")
                    print(f"Product : {item['Product']}")
                    print(f"Process : {item['Process']}")
                    print(f"Quantity: {item['Quantity']}")
                    print(f"Status  : {item['Status']}")

                    found = True
                    break

            if not found:
                print("Record Not Found")

        # -------- DELETE --------
        elif choice == "4":

            product_name = input("Enter Product Name to Delete: ")

            found = False

            for item in dispatch_records:

                if item["Product"].lower() == product_name.lower():

                    dispatch_records.remove(item)
                    save_data()

                    print("Record Deleted Successfully!")

                    found = True
                    break

            if not found:
                print("Record Not Found")

        # -------- EXIT --------
        elif choice == "5":
            break

        else:
            print("Invalid Choice")


# ---------- START PROGRAM ----------
load_data()
dispatch_menu()