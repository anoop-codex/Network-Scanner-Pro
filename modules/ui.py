from colorama import Fore, Style

def title(text):
    print(Fore.CYAN + "═" * 60)
    print(Fore.CYAN + text.center(60))
    print(Fore.CYAN + "═" * 60)


def separator():
    print(Fore.CYAN + "─" * 60)


def success(text):
    print(Fore.GREEN + text)


def warning(text):
    print(Fore.YELLOW + text)


def error(text):
    print(Fore.RED + text)


def info(text):
    print(Fore.WHITE + text)