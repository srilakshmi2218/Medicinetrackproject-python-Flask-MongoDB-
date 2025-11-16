# db_connection.py
from pymongo import MongoClient

def get_database():
    """Connect to MongoDB and return the database."""
    client = MongoClient("mongodb://localhost:27017/")
    db = client["medicineDB"]
    print("✅ Connected to MongoDB successfully!")
    return db
