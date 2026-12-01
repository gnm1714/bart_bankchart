
class Ledger:
    def __init__(self):
        self.ledger_file = "./ledger.txt"

    def get_categories(self):
        for x in self.ledger_file:
            print(x)

    def add_category(self, cat_name):
        if cat_name not in self.ledger_file:
            print("Category " + cat_name + " added.")
        else:
            print("Category " + cat_name + " already exists.")

    def get_category(self, cat_name):
        if cat_name in self.ledger_file:
            pass
        else:
            print("Category " + cat_name + " not found.")
