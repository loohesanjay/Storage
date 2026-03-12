import json
import csv
import pickle
import os

# COLORS: Navy (#001F3F), Aquamarine (#7FDBFF), Coral (#FF851B)

def save_json_student():
    """1. Student database using JSON"""
    data = {"students": [{"id": 1, "name": "Sanjay", "course": "Python"}]}
    with open("database.json", "w") as f:
        json.dump(data, f, indent=4)

def save_csv_employee():
    """2. Employee data storage using CSV"""
    with open("employees.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["ID", "Name", "Role"])
        writer.writerow(["101", "Arun", "Developer"])

def save_pickle_inventory():
    """3. Product inventory using Pickle (Binary format)"""
    inventory = {"Apples": 50, "Bananas": 100}
    with open("inventory.pkl", "wb") as f:
        pickle.dump(inventory, f)

def save_text_notes():
    """5. Notes storage using Text file"""
    with open("notes.txt", "w") as f:
        f.write("Study Python File Handling by Friday.\nFinish 180-day internship.")

if __name__ == "__main__":
    save_json_student()
    save_csv_employee()
    save_pickle_inventory()
    save_text_notes()
    print("All storage types created successfully!")