donations = []
volunteers = []

while True:
    print("\n===== NGO MANAGEMENT SYSTEM =====")
    print("1. Add Donation")
    print("2. Add Volunteer")
    print("3. View Donations")
    print("4. View Volunteers")
    print("5. Total Donation Amount")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        donor = input("Enter donor name: ")
        amount = float(input("Enter donation amount: "))
        donations.append([donor, amount])
        print("Donation added successfully!")

    elif choice == "2":
        volunteer = input("Enter volunteer name: ")
        volunteers.append(volunteer)
        print("Volunteer added successfully!")

    elif choice == "3":
        print("\n--- Donations ---")
        if len(donations) == 0:
            print("No donations recorded.")
        else:
            for donor, amount in donations:
                print(donor, "-", amount)

    elif choice == "4":
        print("\n--- Volunteers ---")
        if len(volunteers) == 0:
            print("No volunteers recorded.")
        else:
            for volunteer in volunteers:
                print(volunteer)

    elif choice == "5":
        total = 0
        for donor, amount in donations:
            total += amount
        print("Total Donations Collected =", total)

    elif choice == "6":
        print("Thank you for using the system.")
        break

    else:
        print("Invalid choice.")
