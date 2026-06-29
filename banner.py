from colorama import Fore, Style, init

init(autoreset=True)

def show_banner():

    print(Fore.CYAN + "=" * 60)
    print(Fore.CYAN + "           🌐 NETWORK SCANNER PRO 🌐")
    print(Fore.CYAN + "=" * 60)

    print(Fore.GREEN + "\nVersion  : v1.0.0")
    print(Fore.YELLOW + "Developer: ANOOP")
    print(Fore.MAGENTA + "Language : Python")

    print(Fore.CYAN + "=" * 60 + Style.RESET_ALL)