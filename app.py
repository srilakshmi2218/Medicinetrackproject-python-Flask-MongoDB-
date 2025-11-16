from flask import Flask, request, jsonify
from flask_cors import CORS
from pymongo import MongoClient
from bson import ObjectId

app = Flask(__name__)
CORS(app)

# Connect MongoDB
client = MongoClient("mongodb://127.0.0.1:27017/")
db = client["medicine_db"]
collection = db["medicines"]

# Convert ObjectId to string
def convert_id(data):
    data["_id"] = str(data["_id"])
    return data

@app.route("/")
def home():
    return "Medicine API is running!"

@app.route("/medicines", methods=["GET"])
def get_medicines():
    medicines = [convert_id(med) for med in collection.find()]
    return jsonify(medicines)

@app.route("/add_medicine", methods=["POST"])
def add_medicine():
    data = request.json
    result = collection.insert_one(data)
    return jsonify({"message": "Medicine added", "id": str(result.inserted_id)})

@app.route("/update_medicine/<id>", methods=["PUT"])
def update_medicine(id):
    data = request.json
    collection.update_one({"_id": ObjectId(id)}, {"$set": data})
    return jsonify({"message": "Medicine updated"})

@app.route("/delete_medicine/<id>", methods=["DELETE"])
def delete_medicine(id):
    collection.delete_one({"_id": ObjectId(id)})
    return jsonify({"message": "Medicine deleted"})

if __name__ == "__main__":
    app.run(debug=True)
