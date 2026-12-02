
class Ledger:
    def __init__(self):
        self.ledger_file = "./ledger.txt"
        self.categories = []

    def get_categories(self):
        for x in range(0, len(self.categories) - 1):
            print(str(x) + ". " + self.categories[x])
        self.ask_add_category()

    def ask_add_category(self):
        choice_num = str(len(self.categories) + 1)
        choice = input(choice_num + ". Add a new category\n")
        if choice == choice_num:
            cat_name = input("What do you want to name the category? ")
            self.add_category(cat_name)

    def add_category(self, cat_name):
        if cat_name not in self.categories:
            self.categories.append(cat_name)
            print("Category " + cat_name + " added.")
        else:
            print("Category " + cat_name + " already exists.")

    def get_category(self, cat_name):
        if cat_name in self.ledger_file:
            pass
        else:
            print("Category " + cat_name + " not found.")
