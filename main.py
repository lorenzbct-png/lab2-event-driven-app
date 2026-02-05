import json

def load_config():
    with open("config.json", "r") as file:
        return json.load(file)

def show_menu():
    print("\n=== Application Menu ===")
    print("1. Show App Info")
    print("2. Greet User")
    print("3. Exit")

def handle_event(choice, config):
    if choice == "1":
        print(f"{config['app_name']} v{config['version']}")
    elif choice == "2":
        name = input("Enter your name: ")
        print(f"Welcome to the application, {name}!")
    elif choice == "3":
        print("Exiting application.")
        return False
    else:
        print("Invalid choice. Please select 1, 2, or 3.")
    return True

def main():
    config = load_config()
    running = True

    while running:
        show_menu()
        choice = input("Choose an option: ")
        running = handle_event(choice, config)

if __name__ == "__main__":
    main()
