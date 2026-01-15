patients = {}

def register_patient():
    pid = input("Enter patient ID: ")
    name = input("Enter patient name: ")
    age = input("Enter age: ")
    doctor = input("Assigned doctor: ")
    patients[pid] = {"name": name, "age": age, "doctor": doctor}
    print("✅ Patient registered")

def view_patients():
    print("\n🏥 Patient Records")
    for pid, info in patients.items():
        print(f"ID: {pid} | Name: {info['name']} | Age: {info['age']} | Doctor: {info['doctor']}")

while True:
    print("\n🏥 Hospital Management System")
    print("1. Register Patient")
    print("2. View Patients")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        register_patient()
    elif choice == "2":
        view_patients()
    elif choice == "3":
        break
    else:
        print("❌ Invalid choice")
