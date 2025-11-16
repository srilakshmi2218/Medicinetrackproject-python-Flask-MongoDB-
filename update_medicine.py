# update_medicine.py
def update_medicine(collection):
    """Update medicine details."""
    name = input("Enter medicine name to update: ").strip()
    med = collection.find_one({"name": {"$regex": f"^{name}$", "$options": "i"}})

    if not med:
        print("❌ Medicine not found.")
        return

    print("Current details:", med)
    new_name = input(f"New name [{med['name']}]: ") or med['name']
    new_manufacturer = input(f"New manufacturer [{med['manufacturer']}]: ") or med['manufacturer']
    new_disease = input(f"New disease [{med['disease']}]: ") or med['disease']
    new_age = input(f"New age limit [{med['age_limit']}]: ") or med['age_limit']

    collection.update_one({"_id": med["_id"]}, {"$set": {
        "name": new_name,
        "manufacturer": new_manufacturer,
        "disease": new_disease,
        "age_limit": new_age
    }})

    print("✅ Medicine updated successfully!")
