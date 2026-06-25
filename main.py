# main.py


from login import login

from store import store_menu

from cutting import cutting_menu

from production import production_menu

from dispatch import dispatch_menu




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


            cutting_menu()





        elif choice == "3":


            production_menu()





        elif choice == "4":


            dispatch_menu()





        elif choice == "5":


            print("System Closed")

            break





        else:


            print("Invalid Choice")