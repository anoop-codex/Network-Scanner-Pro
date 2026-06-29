import os
import shutil
from datetime import datetime


def export_scan():

    source = "history.txt"
    destination_folder = "exports"

    os.makedirs(destination_folder, exist_ok=True)

    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    destination = os.path.join(
        destination_folder,
        f"scan_{timestamp}.txt"
    )

    try:
        shutil.copy(source, destination)

        print("\n✅ Scan exported successfully!")
        print(f"Location : {destination}")

    except FileNotFoundError:
        print("\n❌ No scan history found to export.")

    except Exception as e:
        print(f"\n❌ Error : {e}")

    input("\nPress Enter to continue...")