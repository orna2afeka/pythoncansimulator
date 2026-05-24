import csv
import time

FILE_NAME = "can_log.log"   # here we can change the name of the file

def read_csv(file):
    reader = csv.DictReader(file)

    for row in reader:
        print("CSV:", row)
        time.sleep(0.1)


def read_can_log(file):
    for line in file:
        line = line.strip()

        if not line:
            continue

        parts = line.split()

        timestamp = parts[0].replace("(", "").replace(")", "")
        interface = parts[1]
        can_id, data = parts[2].split("#")

        print(f"CAN LOG: Time={timestamp} | Interface={interface} | ID={can_id} | Data={data}")

        time.sleep(0.1)


def read_text(file):
    for line in file:
        print("TEXT:", line.strip())
        time.sleep(0.1)


with open(FILE_NAME, "r") as file:
    first_line = file.readline()
    file.seek(0)

    if "," in first_line:
        read_csv(file)

    elif "#" in first_line:
        read_can_log(file)

    else:
        read_text(file)