from pathlib import Path
from Ledger import Ledger

def get_ledger():
    try:
        with open("ledger.txt", "x") as _:
            pass
        print("No ledger found. Creating new ledger at " + str(Path.cwd()) + "\\ledger.txt")
    except FileExistsError:
        print("Existing ledger found - " + str(Path.cwd()) + "\\ledger.txt")

def launch_cli() -> Ledger:
    print("Welcome to BART - The Bank Charting App")
    print("Searching for existing ledger...")
    get_ledger()
    ledger = Ledger()

    return ledger
