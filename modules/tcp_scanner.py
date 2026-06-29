import nmap
from modules.ui import title, separator
from modules.loading import Spinner
from modules.history_manager import save_history


def tcp_port_scanner():
    target = input("\nEnter IP Address or Domain: ")

    scanner = nmap.PortScanner()

    try:
        spinner = Spinner("Scanning TCP Ports")
        spinner.start()

        scanner.scan(hosts=target, arguments="-sS")

        spinner.stop()

        title("TCP PORT SCANNER")

        for host in scanner.all_hosts():

            separator()
            print(f"Target : {target}")
            print(f"Host   : {host}")
            separator()

            if "tcp" in scanner[host]:

                print(f"{'PORT':<10}{'STATE':<12}{'SERVICE'}")
                separator()

                open_ports = 0
                history = f"Target : {target}\nHost   : {host}\n\n"

                for port in sorted(scanner[host]["tcp"]):

                    state = scanner[host]["tcp"][port]["state"].upper()
                    service = scanner[host]["tcp"][port]["name"].upper()

                    if state == "OPEN":
                        open_ports += 1

                    print(f"{port:<10}{state:<12}{service}")

                    history += f"{port:<8}{state:<10}{service}\n"

                separator()
                print(f"Open Ports : {open_ports}")
                separator()

                save_history("TCP PORT SCANNER", history)

            else:
                print("No TCP ports found.")

    except Exception as e:
        print(f"\nError : {e}")

    input("\nPress Enter to continue...")