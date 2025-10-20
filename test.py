while True:
    print("1. Remove item")
    print("2. Modify item")
    print("3. Add new entry")
    print("4. View current entries")
    print("5. Exit")

    file_path = input("Please provide the filename or file location: ")
    user_choice = int(input("Choose an option (1-5): "))

    if user_choice == 1:
        item_index = int(input(f"Which item would you like to remove? (1 for 1ST, 2 for 2ND, up to {len(entries)}): "))
        if item_index > len(entries):
            print("Invalid index. Please try again.")
        else:
            entries.pop(item_index - 1)

    elif user_choice == 2:
        item_index = int(input(f"Which item would you like to update? (1 for 1ST, 2 for 2ND, up to {len(entries)}): "))
        if item_index > len(entries):
            print("Invalid index. Please try again.")
        else:
            new_item = input("Enter the new value for the item: ")
            entries[item_index - 1] = new_item

    elif user_choice == 3:
        with open(file_path, "a") as file:
            new_entry = input("What new data would you like to add? ")
            file.write(new_entry + '\n')

    elif user_choice == 4:
        with open(file_path, "r") as file:
            entries = [line.strip() for line in file]
            print("Current entries:", entries)

    elif user_choice == 5:
        break

print("Program terminated.")