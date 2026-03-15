from datetime import datetime

print("\nWelcome to personal journal manager!")
print("Please select an option: ")

while True:
    print("\n1. Add a new entry")
    print("2. View all entries")
    print("3. Search for an entry")
    print("4. Delete all entries")
    print("5. Exit")

    choice = int(input("Enter your choice : "))

    match choice:
        case 1:
            entry = input("Enter your journal entry: ")
            timestamp = datetime.now().strftime("[%Y-%m-%d %H:%M:%S]")
            with open("journal.txt", "a") as file:
                file.write(f"{timestamp}\n{entry}\n\n")
            print("Entry added successfully!")

        case 2:
            try:
                with open("journal.txt", "r") as file:
                    content = file.read()

                if content:
                    print("\nYour journal entries: ")
                    print("-" * 20)
                    print(content)
                else:
                    print("\nNo journal entries found. Start by adding a new entry!")

            except FileNotFoundError:
                print("\nNo journal entries found.")

        case 3:
            search_item = input("Enter a keyword or date to search : ")

            try:
                with open("journal.txt", "r") as file:
                    content = file.read()

                entries = content.split("\n\n")
                entries = [e for e in entries if e]
                matched = [e for e in entries if search_item.lower()
                           in e.lower()]

                if matched:
                    print("Matching entries:")
                    print("-" * 20)
                    for entry in matched:
                        print(entry + "\n")
                else:
                    print(f"\nNo entries found for the keyword: {search_item}")

            except FileNotFoundError:
                print("\nJournal file not found. Add an entry first.")

        case 4:
            sure = input(
                "Are you sure you want to delete all entries? (yes/no): ")

            if sure == "yes":
                try:
                    with open("journal.txt", "w") as file:
                        pass
                    print("\nAll entries deleted successfully!")
                except Exception as e:
                    print(f"\nAn error occurred: {e}")
            else:
                print("\nDeletion cancelled")

        case 5:
            print("\nThank you for using personal journal manager. Goodbye!")
            exit()

        case _:
            print("\nInvalid choice. Please enter a number between 1 and 5.")
