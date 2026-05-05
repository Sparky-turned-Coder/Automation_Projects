from datetime import datetime
import csv
import random
import time

filename = "my_log.csv"
header = ["timestamp", "temp", "humidity"]
index = 0


# def add_row(data_dict):
#     write_header = not os.path.exists(filename) or os.stat(filename).st_size == 0
#
#     with open(filename, mode="a", newline="") as file:
#         writer = csv.DictWriter(file, fieldnames=header)
#         if write_header:
#             writer.writeheader()  # only writes once per file creation
#         writer.writerow(data_dict)


while True:

    time_now = datetime.now()
    temp = round(random.uniform(68.0, 75.9), 2)
    humidity = round(random.uniform(40.0, 60.0), 2)

    timestamp = time_now.strftime("%Y-%m-%d %H:%M:%S")

    with open(filename, mode="a", newline="") as file:
        head_writer = csv.DictWriter(file, fieldnames=header)
        writer = csv.writer(file)
        if index == 0:
            head_writer.writeheader()

        writer.writerow([timestamp, temp, humidity])

    print([timestamp, temp, humidity])
    time.sleep(7)
