import nmap
from modules.ui import title, separator
from modules.loading import Spinner
from modules.history_manager import save_history


def os_detection():
    target = input("\nEnter IP Address or Domain: ")

    scanner = nmap.PortScanner()

    try:
        spinner = Spinner("Detecting Operating System")
        spinner.start()

        scanner.scan(hosts=target, arguments="-O")

        spinner.stop()

        title("OPERATING SYSTEM DETECTION")

        for host in scanner.all_hosts():

            separator()
            print(f"Target : {target}")
            print(f"Host   : {host}")
            separator()

            history = f"Target : {target}\nHost   : {host}\n\n"

            if "osmatch" in scanner[host] and scanner[host]["osmatch"]:

                print("Possible Operating Systems\n")
                history += "Possible Operating Systems\n\n"

                for os_match in scanner[host]["osmatch"]:

                    name = os_match["name"]
                    accuracy = os_match["accuracy"]

                    print(f"Name     : {name}")
                    print(f"Accuracy : {accuracy}%")
                    print("-" * 40)

                    history += (
                        f"Name     : {name}\n"
                        f"Accuracy : {accuracy}%\n"
                        + "-" * 40 + "\n"
                    )

                save_history("OS DETECTION", history)

            else:
                print("No Operating System detected.")

    except Exception as e:
        print(f"\nError : {e}")

    input("\nPress Enter to continue...")