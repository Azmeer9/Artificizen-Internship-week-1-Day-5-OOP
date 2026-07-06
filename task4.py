import json


student_records = [
    {
        "name": "Azmeer",
        "roll_number": 11,
        "cgpa": 3.92
    },
    {
        "name": "Areeb",
        "roll_number": 17,
        "cgpa": 3.65
    },
    {
        "name": "Usman",
        "roll_number": 24,
        "cgpa": 3.48
    }
]


def save_data(file_name, records):
    with open(file_name, "w") as file:
        json.dump(records, file, indent=4)


def load_data(file_name):
    with open(file_name, "r") as file:
        return json.load(file)


if __name__ == "__main__":
    json_file = "class_data.json"

    save_data(json_file, student_records)
    print("Student data has been saved successfully.")

    saved_records = load_data(json_file)

    print("\nStudent Records:")
    for record in saved_records:
        print(
            f"Name: {record['name']}, "
            f"Roll No: {record['roll_number']}, "
            f"CGPA: {record['cgpa']}"
        )