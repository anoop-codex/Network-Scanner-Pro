import nmap
from modules.ui import title, separator
from modules.loading import Spinner
from modules.history_manager import save_history


def service_detection():
    target = input("\nEnter IP Address or Domain: ")

    scanner = nmap.PortScanner()

    try:
        spinner = Spinner("Detecting Services")
        spinner.start()

        scanner.scan(hosts=target, arguments="-sV")

        spinner.stop()

        title("SERVICE DETECTION")

        for host in scanner.all_hosts():

            separator()
            print(f"Target : {target}")
            print(f"Host   : {host}")
            separator()

            if "tcp" in scanner[host]:

                print(f"{'PORT':<8}{'STATE':<10}{'SERVICE':<18}VERSION")
                separator()

                history = f"Target : {target}\nHost   : {host}\n\n"

                for port in sorted(scanner[host]["tcp"]):

                    state = scanner[host]["tcp"][port]["state"].upper()
                    service = scanner[host]["tcp"][port]["name"].upper()

                    version = scanner[host]["tcp"][port]["version"]

                    if version == "":
                        version = "UNKNOWN"

                    print(f"{port:<8}{state:<10}{service:<18}{version}")

                    history += (
                        f"{port:<8}"
                        f"{state:<10}"
                        f"{service:<18}"
                        f"{version}\n"
                    )

                separator()

                save_history("SERVICE DETECTION", history)

            else:
                print("No services detected.")

    except Exception as e:
        print(f"\nError : {e}")

    input("\nPress Enter to continue...")