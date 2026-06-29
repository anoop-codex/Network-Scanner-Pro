from modules.history_manager import save_history
from modules.loading import Spinner
import nmap


def host_discovery():
    target = input("\nEnter IP Address or Domain: ")

    scanner = nmap.PortScanner()

    try:
        spinner = Spinner("Scanning Network")
        spinner.start()

        scanner.scan(hosts=target, arguments="-sn")

        spinner.stop()

        if len(scanner.all_hosts()) == 0:
            print("No active hosts found.")

        for host in scanner.all_hosts():

            state = scanner[host].state()

            print("=" * 50)
            print(f"Host : {host}")
            print(f"State: {state.upper()}")
            print("=" * 50)

            history = f"""
Target : {target}
Host   : {host}
State  : {state.upper()}
"""

            save_history("HOST DISCOVERY", history)

    except Exception as e:
        print(f"\nError: {e}")

    input("\nPress Enter to continue...")