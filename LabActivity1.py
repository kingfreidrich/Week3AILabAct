def check_borrowing(overdue_books, status):
    if overdue_books:
        return "Not allowed: overdue books"
    elif status == "suspended":
        return "Not allowed: suspended account"
    else:
        return "Borrowing allowed"


successful_borrowers = 0

while True:
    name = input("Enter student name (or 'exit' to stop): ").strip()

    if name.lower() == "exit":
        break

    overdue_input = input("Do you have overdue books? (Yes/No): ").strip().lower()
    status = input("Enter status (active/suspended): ").strip().lower()
    books = int(input("How many books do you want to borrow? "))

    has_overdue = overdue_input == "yes"

    result = check_borrowing(has_overdue, status)

    if result == "Borrowing allowed":
        if books <= 0:
            print(name + ": Error - You must borrow at least 1 book.")
        elif books > 3:
            print(name + ": Warning! Only 3 books are allowed.")
            print("Borrowing approved for 3 books.")
            successful_borrowers += 1
        else:
            print(name + ": Borrowing approved for", books, "book(s).")
            successful_borrowers += 1

    elif result == "Not allowed: overdue books":
        print(name + ": Not allowed - overdue books.")

    elif result == "Not allowed: suspended account":
        print(name + ": Not allowed - suspended account.")

    print()

print("Library session ended.")
print("Total successful borrowers:", successful_borrowers)