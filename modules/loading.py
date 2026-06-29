import threading
import itertools
import sys
import time

class Spinner:

    def __init__(self, message="Scanning"):
        self.message = message
        self.running = False

    def spin(self):
        for symbol in itertools.cycle(["|", "/", "-", "\\"]):
            if not self.running:
                break

            sys.stdout.write(f"\r{self.message}... {symbol}")
            sys.stdout.flush()
            time.sleep(0.1)

        sys.stdout.write("\r" + " " * 60 + "\r")

    def start(self):
        self.running = True
        self.thread = threading.Thread(target=self.spin)
        self.thread.start()

    def stop(self):
        self.running = False
        self.thread.join()
        print(f"✔ {self.message} completed.\n")