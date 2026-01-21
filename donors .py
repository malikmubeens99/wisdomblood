file = "donors.txt"

blood_groups = ["A+", "A-", "B+", "B-", "AB+", "AB-", "O+", "O-"]
cities = ["Karachi", "Lahore", "Islamabad", "Rawalpindi", "Faisalabad", "Multan"]


def selection(options, title):
    print(f"\nSelect {title}:")
    for i in range(len(options)):
        print(f"{i+1}. {options[i]}")

    while True:
        choice = input("Enter number: ")
        if choice.isdigit() and 1 <= int(choice) <= len(options):
            return options[int(choice) - 1]
        else:
            print("Invalid choice! Try again.")


def become_a_donor():
    print("\n Donor Registration ")

    name = input("Enter name: ").strip()

    blood = selection(blood_groups, "Blood Group")
    city = selection(cities, "City")

    while True:
        phone = input("Enter phone number (min 11 digits): ").strip()
        if phone.isdigit() and len(phone) >= 11:
            break
        else:
            print("Invalid phone number!")

    f = open(file, "a")
    f.write(name + "," + blood + "," + city + "," + phone + "\n")
    f.close()

    print("\n Donor added successfully!")


def find_a_donor():
    print("\n Search Donor ")

    blood = selection(blood_groups, "Blood Group")
    city = selection(cities, "City")

    found = False
    f = open(file, "r")

    for line in f:
        data = line.split(",")

        if len(data) >= 4:
            if data[1].strip() == blood and data[2].strip() == city:
                print("\nDonor Found:")
                print("Name :", data[0].strip())
                print("Blood:", data[1].strip())
                print("City :", data[2].strip())
                print("Phone:", data[3].strip())
                found = True

    f.close()

    if not found:
        print("No donor found.")


def view_all_donors():
    print("\nAll Donors")

    f = open(file, "r")
    count = 0

    for line in f:
        data = line.strip().split(",")
        if len(data) >= 4:
            print("\n-----------------")
            print("Name :", data[0])
            print("Blood:", data[1])
            print("City :", data[2])
            print("Phone:", data[3])
            count =count + 1

    f.close()

    if count == 0:
        print("No donors found.")


# Main 
print("""
██     ██ ██ ███████ ██████   ██████  ███    ███
██     ██ ██ ██      ██   ██ ██    ██ ████  ████
██  █  ██ ██ ███████ ██   ██ ██    ██ ██ ████ ██
██ ███ ██ ██      ██ ██   ██ ██    ██ ██  ██  ██
 ███ ███  ██ ███████ ██████   ██████  ██      ██

██████  ██       ██████   ██████  ██████
██   ██ ██      ██    ██ ██    ██ ██   ██
██████  ██      ██    ██ ██    ██ ██   ██
██   ██ ██      ██    ██ ██    ██ ██   ██
██████  ███████  ██████   ██████  ██████

 ██████  ██████  ███    ██ ███    ██ ███████  ██████ ███████
██      ██    ██ ████   ██ ████   ██ ██      ██         ██
██      ██    ██ ██ ██  ██ ██ ██  ██ █████   ██         ██
██      ██    ██ ██  ██ ██ ██  ██ ██ ██      ██         ██
 ██████  ██████  ██   ████ ██   ████ ███████  ██████    ██
""")

while True:
    print("\n Blood Donor System ")
    print("1. Become a Donor")
    print("2. Find a Donor")
    print("3. View All Donors")
    print("4. Exit")

    select = input("Select: ")

    if select == "1":
        become_a_donor()
    elif select == "2":
        find_a_donor()
    elif select == "3":
        view_all_donors()
    elif select == "4":
        print("Program Ended")
        break
    else:
        print("Invalid selection")
