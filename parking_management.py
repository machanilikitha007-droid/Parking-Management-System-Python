parking = {}


def park_vehicle():
    slot = input("Enter Parking Slot: ")

    if slot in parking:
        print("Parking slot is already occupied.")
        return

    vehicle_no = input("Enter Vehicle Number: ")
    owner = input("Enter Owner Name: ")

    parking[slot] = {
        "vehicle": vehicle_no,
        "owner": owner
    }

    print("Vehicle parked successfully!")


def view_parking():
    if not parking:
        print("No vehicles are parked.")
        return

    print("\n===== PARKING DETAILS =====")

    for slot, vehicle in parking.items():
        print("Slot:", slot)
        print("Vehicle Number:", vehicle["vehicle"])
        print("Owner:", vehicle["owner"])
        print("--------------------------")


def search_vehicle():
    vehicle_no = input("Enter Vehicle Number to search: ")

    for slot, vehicle in parking.items():
        if vehicle["vehicle"] == vehicle_no:
            print("\nVehicle Found!")
            print("Parking Slot:", slot)
            print("Vehicle Number:", vehicle["vehicle"])
            print("Owner:", vehicle["owner"])
            return

    print("Vehicle not found.")


def remove_vehicle():
    slot = input("Enter Parking Slot to free: ")

    if slot in parking:
        del parking[slot]
        print("Vehicle removed successfully!")
    else:
        print("Parking slot is empty.")


while True:
    print("\n===== PARKING MANAGEMENT SYSTEM =====")
    print("1. Park Vehicle")
    print("2. View Parking")
    print("3. Search Vehicle")
    print("4. Remove Vehicle")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        park_vehicle()
    elif choice == "2":
        view_parking()
    elif choice == "3":
        search_vehicle()
    elif choice == "4":
        remove_vehicle()
    elif choice == "5":
        print("Thank you!")
        break
    else:
        print("Invalid choice. Try again.")
