from modules.ui import title, separator


def about():

    title("ABOUT NETWORK SCANNER PRO")

    print("Version      : v1.0.0")
    print("Developer    : ANOOP")
    print("Language     : Python")
    print("Library      : python-nmap")
    print("Platform     : Windows / Linux")

    separator()

    print("FEATURES")

    print("✔ Host Discovery")
    print("✔ TCP Port Scanner")
    print("✔ UDP Port Scanner")
    print("✔ Service Detection")
    print("✔ OS Detection")
    print("✔ Scan History")
    print("✔ Export Scan")

    separator()

    print("Thank you for using Network Scanner Pro!")

    input("\nPress Enter to continue...")