from colorama import Fore, init

from banner import show_banner

from modules.host_discovery import host_discovery
from modules.tcp_scanner import tcp_port_scanner
from modules.udp_scanner import udp_port_scanner
from modules.service_detection import service_detection
from modules.os_detection import os_detection
from modules.scan_history import show_history
from modules.export_scan import export_scan
from modules.about import about
from modules.clear_history import clear_history

init(autoreset=True)


def main():

    while True:

        show_banner()

        print(Fore.CYAN + "\nMAIN MENU\n")

        print(Fore.GREEN + "1. Host Discovery")
        print(Fore.GREEN + "2. TCP Port Scanner")
        print(Fore.GREEN + "3. UDP Port Scanner")
        print(Fore.GREEN + "4. Service Detection")
        print(Fore.GREEN + "5. OS Detection")
        print(Fore.GREEN + "6. Scan History")
        print(Fore.GREEN + "7. Export Scan")
        print(Fore.GREEN + "8. Clear History")
        print(Fore.GREEN + "9. About")
        print(Fore.RED + "10. Exit")

        choice = input(Fore.YELLOW + "\nChoose an option: ")

        if choice == "1":
            host_discovery()

        elif choice == "2":
            tcp_port_scanner()

        elif choice == "3":
            udp_port_scanner()

        elif choice == "4":
            service_detection()

        elif choice == "5":
            os_detection()

        elif choice == "6":
            show_history()

        elif choice == "7":
            export_scan()

        elif choice == "8":
            clear_history()

        elif choice == "9":
            about()

        elif choice == "10":
            print(Fore.CYAN + "\n==========================================")
            print("   Thank you for using")
            print("     NETWORK SCANNER PRO")
            print("      Happy Scanning! 🚀")
            print("==========================================\n")
            break

        else:
            print(Fore.RED + "\n❌ Invalid option!")
            input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()