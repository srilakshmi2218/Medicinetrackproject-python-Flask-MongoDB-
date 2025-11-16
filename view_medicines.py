# view_medicines.py
def view_medicines(collection):
    """Display all medicines."""
    medicines = collection.find()
    print("\n=== Medicine List ===")
    for med in medicines:
        print(f"Name: {med['name']}, Manufacturer: {med['manufacturer']}, Disease: {med['disease']}, Age: {med['age_limit']}")
