CAR_LIMIT = 20
BIKE_LIMIT = 30
CAR_FIRST = 30
CAR_EXTRA = 20
BIKE_FIRST = 10
BIKE_EXTRA = 5

PARKED_FILE = "parked.txt"
HISTORY_FILE = "history.txt"


# Read a safe number
def read_int(prompt, low, high):
    while True:
        try:
            n = int(input(prompt))
            if low <= n <= high:
                return n
            print("Enter a value from", low, "to", high)
        except ValueError:
            print("Enter a valid number!")


# Validate vehicle number
def valid_number(n):
    n = n.upper()
    if len(n) not in (9, 10):
        return False
    return (n[:2].isalpha() and n[2:4].isdigit()
            and n[4:-4].isalpha() and n[-4:].isdigit())


# Validate date
def leap_year(y):
    return y % 400 == 0 or (y % 4 == 0 and y % 100 != 0)


def valid_date(d):
    p = d.split("-")

    if len(p) != 3:
        return False

    if not all(x.isdigit() for x in p):
        return False

    if len(p[0]) != 2 or len(p[1]) != 2 or len(p[2]) != 4:
        return False

    day, month, year = int(p[0]), int(p[1]), int(p[2])

    if year < 1 or month < 1 or month > 12:
        return False

    days = [31, 28, 31, 30, 31, 30,
            31, 31, 30, 31, 30, 31]

    if leap_year(year):
        days[1] = 29

    return 1 <= day <= days[month - 1]


# Convert date into days
def date_days(d):
    p = d.split("-")
    day, month, year = int(p[0]), int(p[1]), int(p[2])

    y = year - 1
    total = y * 365 + y // 4 - y // 100 + y // 400

    days = [31, 28, 31, 30, 31, 30,
            31, 31, 30, 31, 30, 31]

    if leap_year(year):
        days[1] = 29

    for i in range(month - 1):
        total += days[i]

    return total + day


# Validate time
def valid_time(t):
    p = t.split(":")

    if len(p) != 2:
        return False

    if len(p[0]) != 2 or len(p[1]) != 2:
        return False

    if not (p[0].isdigit() and p[1].isdigit()):
        return False

    h, m = int(p[0]), int(p[1])

    return 0 <= h <= 23 and 0 <= m <= 59


def time_minutes(t):
    p = t.split(":")
    return int(p[0]) * 60 + int(p[1])


# Read text file
def read_file(filename):
    records = []

    try:
        f = open(filename, "r")
        next(f)

        for line in f:
            data = line.strip().split("|")

            if len(data) > 1:
                records.append(data)

        f.close()

    except FileNotFoundError:
        pass

    return records


# Save parked vehicles
def save_parked(records):
    f = open(PARKED_FILE, "w")

    f.write("Slot|VehicleNo|Type|EntryDate|EntryTime\n")

    for r in records:
        f.write("|".join(r) + "\n")

    f.close()


# Create files with sample records
def create_files():
    try:
        f = open(PARKED_FILE, "r")
        f.close()

    except FileNotFoundError:
        f = open(PARKED_FILE, "w")

        f.write("Slot|VehicleNo|Type|EntryDate|EntryTime\n")

        samples = [
            ["C01", "TN33AB1234", "CAR", "16-10-2026", "09:15"],
            ["C02", "TN36CD5678", "CAR", "16-10-2026", "10:00"],
            ["C03", "TN37EF1234", "CAR", "16-10-2026", "08:30"],
            ["C04", "TN38GH5678", "CAR", "16-10-2026", "11:00"],
            ["C05", "TN39JK1234", "CAR", "16-10-2026", "12:00"],
            ["B01", "TN40LM5678", "BIKE", "16-10-2026", "09:00"],
            ["B02", "TN41NP1234", "BIKE", "16-10-2026", "10:15"],
            ["B03", "TN42QR5678", "BIKE", "16-10-2026", "08:45"],
            ["B04", "TN43ST1234", "BIKE", "16-10-2026", "11:30"],
            ["B05", "TN44UV5678", "BIKE", "16-10-2026", "12:15"]
        ]

        for r in samples:
            f.write("|".join(r) + "\n")

        f.close()

    try:
        f = open(HISTORY_FILE, "r")
        f.close()

    except FileNotFoundError:
        f = open(HISTORY_FILE, "w")

        f.write("ExitDate|VehicleNo|Type|EntryDate|EntryTime|ExitTime|Fee\n")

        samples = [
            ["16-10-2026", "TN33AB1234", "CAR", "16-10-2026", "09:15", "12:40", "90"],
            ["16-10-2026", "TN36CD5678", "CAR", "16-10-2026", "08:00", "10:00", "50"],
            ["16-10-2026", "TN37EF1234", "CAR", "16-10-2026", "10:00", "13:00", "70"],
            ["16-10-2026", "TN38GH5678", "CAR", "16-10-2026", "09:00", "11:00", "50"],
            ["16-10-2026", "TN39JK1234", "CAR", "16-10-2026", "08:00", "12:00", "90"],
            ["16-10-2026", "TN40LM5678", "BIKE", "16-10-2026", "09:00", "11:00", "15"],
            ["16-10-2026", "TN41NP1234", "BIKE", "16-10-2026", "10:00", "12:00", "15"],
            ["16-10-2026", "TN42QR5678", "BIKE", "16-10-2026", "08:00", "09:00", "10"],
            ["16-10-2026", "TN43ST1234", "BIKE", "16-10-2026", "11:00", "14:00", "20"],
            ["16-10-2026", "TN44UV5678", "BIKE", "16-10-2026", "12:00", "14:00", "15"]
        ]

        for r in samples:
            f.write("|".join(r) + "\n")

        f.close()


# Vehicle entry
def vehicle_entry(today):
    number = input("Vehicle number: ").upper()

    if "|" in number or not valid_number(number):
        print("Invalid vehicle number!")
        return

    records = read_file(PARKED_FILE)

    for r in records:
        if r[1] == number:
            print("Vehicle already inside!")
            return

    vtype = input("Type (CAR/BIKE): ").upper()

    if vtype not in ("CAR", "BIKE"):
        print("Invalid vehicle type!")
        return

    if vtype == "CAR":
        limit, prefix = CAR_LIMIT, "C"
    else:
        limit, prefix = BIKE_LIMIT, "B"

    occupied = [r[0] for r in records if r[2] == vtype]

    if len(occupied) >= limit:
        print("Parking slots are full!")
        return

    entry = input("Entry time (HH:MM): ")

    if "|" in entry or not valid_time(entry):
        print("Invalid entry time!")
        return

    slot = ""

    for i in range(1, limit + 1):
        candidate = prefix + str(i).zfill(2)

        if candidate not in occupied:
            slot = candidate
            break

    records.append([slot, number, vtype, today, entry])

    save_parked(records)

    print("Vehicle parked successfully!")
    print("Allocated slot:", slot)
    print("Entry date:", today)


# Calculate parking fee
def parking_fee(vtype, minutes):
    hours = max(1, (minutes + 59) // 60)

    if vtype == "CAR":
        fee = CAR_FIRST + (hours - 1) * CAR_EXTRA
    else:
        fee = BIKE_FIRST + (hours - 1) * BIKE_EXTRA

    return hours, fee


# Vehicle exit
def vehicle_exit():
    number = input("Vehicle number: ").upper()

    records = read_file(PARKED_FILE)

    for r in records:
        if r[1] == number:

            slot, number, vtype, entry_date, entry = r

            exit_date = input("Exit date (DD-MM-YYYY): ")

            if not valid_date(exit_date):
                print("Invalid exit date!")
                return

            exit_time = input("Exit time (HH:MM): ")

            if "|" in exit_time or not valid_time(exit_time):
                print("Invalid exit time!")
                return

            total_days = date_days(exit_date) - date_days(entry_date)

            minutes = (total_days * 1440 +
                       time_minutes(exit_time) -
                       time_minutes(entry))

            if minutes < 0:
                print("Exit cannot be before entry!")
                return

            hours, fee = parking_fee(vtype, minutes)

            f = open(HISTORY_FILE, "a")

            f.write(exit_date + "|" + number + "|" + vtype + "|"
                    + entry_date + "|" + entry + "|"
                    + exit_time + "|" + str(fee) + "\n")

            f.close()

            records.remove(r)
            save_parked(records)

            print("\n--- PARKING BILL ---")
            print("Slot:", slot)
            print("Vehicle:", number)
            print("Type:", vtype)
            print("Entry Date:", entry_date)
            print("Exit Date:", exit_date)
            print("Entry Time:", entry)
            print("Exit Time:", exit_time)
            print("Total Hours:", hours)
            print("Parking Fee: Rs.", fee)

            return

    print("Vehicle not found!")


# Display slots
def show_slots():
    records = read_file(PARKED_FILE)

    for vtype in ("CAR", "BIKE"):

        if vtype == "CAR":
            limit, prefix = CAR_LIMIT, "C"
        else:
            limit, prefix = BIKE_LIMIT, "B"

        occupied = [r[0] for r in records if r[2] == vtype]
        free = []

        print("\n", vtype, "SLOTS")

        for i in range(1, limit + 1):
            slot = prefix + str(i).zfill(2)

            if slot in occupied:
                print(slot, "- Occupied")
            else:
                print(slot, "- Free")
                free.append(slot)

        print("Free:", len(free), "Occupied:", len(occupied))


# Search vehicle
def search_vehicle():
    number = input("Vehicle number: ").upper()

    records = read_file(PARKED_FILE)

    for r in records:
        if r[1] == number:

            print("Vehicle found!")
            print("Slot:", r[0])
            print("Vehicle No:", r[1])
            print("Type:", r[2])
            print("Entry Date:", r[3])
            print("Entry Time:", r[4])

            return

    print("Vehicle not found!")


# Daily collection
def daily_collection():
    report_date = input("Date (DD-MM-YYYY): ")

    if not valid_date(report_date):
        print("Invalid date!")
        return

    history = read_file(HISTORY_FILE)

    car_count = bike_count = 0
    car_total = bike_total = 0

    for r in history:

        if len(r) != 7:
            continue

        if r[0] == report_date:

            try:
                fee = int(r[6])
            except ValueError:
                continue

            if r[2] == "CAR":
                car_count += 1
                car_total += fee

            elif r[2] == "BIKE":
                bike_count += 1
                bike_total += fee

    print("\n--- DAILY COLLECTION ---")
    print("Date:", report_date)
    print("Cars:", car_count, "Fees: Rs.", car_total)
    print("Bikes:", bike_count, "Fees: Rs.", bike_total)
    print("Total vehicles:", car_count + bike_count)
    print("Total fees: Rs.", car_total + bike_total)


# Display all parked vehicles
def show_all_parked():
    records = read_file(PARKED_FILE)

    print("\n--- ALL PARKED VEHICLES ---")

    if not records:
        print("No vehicles found!")
        return

    for r in records:

        print("Slot:", r[0])
        print("Vehicle No:", r[1])
        print("Type:", r[2])
        print("Entry Date:", r[3])
        print("Entry Time:", r[4])
        print("--------------------")


# Display complete parking history

def show_all_history():
    print("\n--- COMPLETE PARKING DETAILS ---")

    # Exited vehicles
    history = read_file(HISTORY_FILE)

    print("\n--- EXITED VEHICLES ---")

    if not history:
        print("No exited vehicles!")

    else:
        for r in history:
            if len(r) != 7:
                print("Invalid history record:", r)
                continue

            print("Exit Date:", r[0])
            print("Vehicle No:", r[1])
            print("Type:", r[2])
            print("Entry Date:", r[3])
            print("Entry Time:", r[4])
            print("Exit Time:", r[5])
            print("Fee: Rs.", r[6])
            print("--------------------")

    # Vehicles still inside
    parked = read_file(PARKED_FILE)

    print("\n--- VEHICLES CURRENTLY INSIDE ---")

    if not parked:
        print("No vehicles inside!")

    else:
        for r in parked:
            if len(r) != 5:
                print("Invalid parked record:", r)
                continue

            print("Slot:", r[0])
            print("Vehicle No:", r[1])
            print("Type:", r[2])
            print("Entry Date:", r[3])
            print("Entry Time:", r[4])
            print("Status: Still Parked")
            print("--------------------")



# Main menu
def main():
    create_files()

    # Enter today's date only once
    today = input("Enter today's date (DD-MM-YYYY): ")

    while not valid_date(today):
        print("Invalid date!")
        today = input("Enter today's date (DD-MM-YYYY): ")

    while True:

        print("\n===== PARKING LOT MANAGER =====")
        print("1. Vehicle Entry")
        print("2. Vehicle Exit")
        print("3. Show Slots")
        print("4. Search Vehicle")
        print("5. Show All Parked Vehicles")
        print("6. Show Complete History")
        print("7. Daily Collection")
        print("8. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            vehicle_entry(today)

        elif choice == "2":
            vehicle_exit()

        elif choice == "3":
            show_slots()

        elif choice == "4":
            search_vehicle()

        elif choice == "5":
            show_all_parked()

        elif choice == "6":
            show_all_history()

        elif choice == "7":
            daily_collection()

        elif choice == "8":
            print("Thank you!")
            break

        else:
            print("Invalid choice! Try again.")


main()