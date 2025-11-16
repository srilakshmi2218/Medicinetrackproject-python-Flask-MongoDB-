# add_medicine.py
def add_medicine(collection):
    """Insert a new medicine record."""
    name = input("Enter medicine name: ").strip()
    manufacturer = input("Enter manufacturer: ").strip()
    disease = input("Enter disease treated: ").strip()
    age_limit = input("Enter age limit: ").strip()

    medicine = {
        "name": name,
        "manufacturer": manufacturer,
        "disease": disease,
        "age_limit": age_limit
    }

    collection.insert_one(medicine)
    print("✅ Medicine added successfully!")
    fetch(`${API_URL}/add`, {
  method: "POST",
  headers: {"Content-Type": "application/json"},
  body: JSON.stringify({
    name: name,
    manufacturer: manufacturer,
    disease: disease,
    age_limit: age
  })
});

