from launch_cli import launch_cli
from main_menu import main_menu

def main():
    ledger = launch_cli()
    main_menu(ledger)

if __name__ == "__main__":
    main()
