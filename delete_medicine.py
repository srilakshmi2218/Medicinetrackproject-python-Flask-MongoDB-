# delete_medicine.py
def delete_medicine(collection):
    """Delete a medicine by name."""
    name = input("Enter medicine name to delete: ").strip()
    result = collection.delete_one({"name": {"$regex": f"^{name}$", "$options": "i"}})

    if result.deleted_count > 0:
        print("🗑️ Medicine deleted successfully!")
    else:
        print("❌ Medicine not found.")

