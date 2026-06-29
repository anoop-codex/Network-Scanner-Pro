def show_history():
    print("\n========== SCAN HISTORY ==========\n")

    try:
        with open("history.txt", "r") as file:
            print(file.read())

    except FileNotFoundError:
        print("No scan history found.")

    input("\nPress Enter to continue...")