# search_medicine.py
def search_medicine(collection):
    """Find a medicine by name."""
    name = input("Enter medicine name to search: ").strip()
    result = collection.find_one({"name": {"$regex": f"^{name}$", "$options": "i"}})
    if result:
        print(f"✅ Found -> {result}")
    else:
        print("❌ Medicine not found.")
