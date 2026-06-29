from datetime import datetime

def save_history(title, content):

    with open("history.txt", "a") as file:

        file.write("\n")
        file.write("=" * 60 + "\n")
        file.write(title + "\n")
        file.write("=" * 60 + "\n")
        file.write(content + "\n")
        file.write(f"Time : {datetime.now()}\n")
        file.write("=" * 60 + "\n")