import nmap
from modules.ui import title, separator
from modules.loading import Spinner
from modules.history_manager import save_history


def udp_port_scanner():
    target = input("\nEnter IP Address or Domain: ")

    scanner = nmap.PortScanner()

    try:
        spinner = Spinner("Scanning UDP Ports")
        spinner.start()

        scanner.scan(hosts=target, arguments="-sU --top-ports 20")

        spinner.stop()

        title("UDP PORT SCANNER")

        for host in scanner.all_hosts():

            separator()
            print(f"Target : {target}")
            print(f"Host   : {host}")
            separator()

            if "udp" in scanner[host]:

                print(f"{'PORT':<10}{'STATE':<18}{'SERVICE'}")
                separator()

                open_ports = 0
                history = f"Target : {target}\nHost   : {host}\n\n"

                for port in sorted(scanner[host]["udp"]):

                    state = scanner[host]["udp"][port]["state"].upper()
                    service = scanner[host]["udp"][port]["name"].upper()

                    if "OPEN" in state:
                        open_ports += 1

                    print(f"{port:<10}{state:<18}{service}")

                    history += f"{port:<8}{state:<18}{service}\n"

                separator()
                print(f"Open/Open|Filtered Ports : {open_ports}")
                separator()

                save_history("UDP PORT SCANNER", history)

            else:
                print("No UDP ports found.")

    except Exception as e:
        print(f"\nError : {e}")

    input("\nPress Enter to continue...")