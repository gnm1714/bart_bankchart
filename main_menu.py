from pathlib import Path

def import_csv(ledger):
    csv_name = input("Please add the CSV file to this directory, and specify its name here: ")
    for line in Path(csv_name).read_text().splitlines():
        print(line)
        print("What category does this transaction belong in: ")
        ledger.get_categories()

def categories():
    pass

def spending():
    pass

def main_menu(ledger):
    print("Please select an option:")
    print("1. Add New Transactions")
    print("2. View/Edit Categories")
    print("3. View Spending")

    choice = input("Option: ")

    match choice:
        case "1":
            import_csv(ledger)
        case "2":
            categories()
        case "3":
            spending()
        case _:
            main_menu(ledger)
