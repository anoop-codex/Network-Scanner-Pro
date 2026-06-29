from modules.ui import title, separator


def clear_history():

    title("CLEAR SCAN HISTORY")

    choice = input("Are you sure you want to clear all scan history? (Y/N): ").strip().upper()

    if choice == "Y":
        with open("history.txt", "w") as file:
            file.write("")

        separator()
        print("✔ Scan history cleared successfully.")
        separator()

    else:
        separator()
        print("History was not cleared.")
        separator()

    input("\nPress Enter to continue...")