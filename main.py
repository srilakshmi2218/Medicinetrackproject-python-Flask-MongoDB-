# main.py
from db_connection import get_database
from add_medicine import add_medicine
from view_medicines import view_medicines
from search_medicine import search_medicine
from update_medicine import update_medicine
from delete_medicine import delete_medicine

def menu():
    db = get_database()
    collection = db["medicines"]

    while True:
        print("\n=== Medicine Tracker Menu ===")
        print("1. Add Medicine")
        print("2. View Medicines")
        print("3. Search Medicine")
        print("4. Update Medicine")
        print("5. Delete Medicine")
        print("6. Exit")
        choice = input("Enter your choice (1-6): ")

        if choice == "1":
            add_medicine(collection)
        elif choice == "2":
            view_medicines(collection)
        elif choice == "3":
            search_medicine(collection)
        elif choice == "4":
            update_medicine(collection)
        elif choice == "5":
            delete_medicine(collection)
        elif choice == "6":
            print("👋 Exiting... Goodbye!")
            break
        else:
            print("❌ Invalid choice. Please try again.")

if __name__ == "__main__":
    menu()
