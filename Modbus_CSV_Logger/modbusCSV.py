import csv
import os
import random
import time
from datetime import datetime

filename = "my_log.csv"
header = ["timestamp", "temp", "humidity"]
empty_file = not os.path.isfile(filename) or os.path.getsize(filename) == 0

with open(filename, mode="a", newline="") as file:
    writer = csv.writer(file)
    if empty_file:
        writer.writerow(header)
    while True:

        time_now = datetime.now()
        temp = round(random.uniform(68.0, 75.9), 2)
        humidity = round(random.uniform(40.0, 60.0), 2)

        timestamp = time_now.strftime("%Y-%m-%d %H:%M:%S")

        writer.writerow([timestamp, temp, humidity])  # writes to buffer
        file.flush()  # pushes buffer to OS/disk layer

        # printing to terminal to see outputs display for testing
        print(f"{timestamp} | Temp: {temp}F | Humidity: {humidity}%")
        time.sleep(2)

# So, on lines 23 and 24, our flow now is:
# collect data > write row > force write to disk

# This allows us to save data as it's collected to the disk, because without it we are collecting
# and storing data in a buffer (our loop runs forever while leaving the file open) that we could
# then lose if the program crashes.

# This is the difference in our new program. The last one opened and closed the CSV file on every
# iteration, storing data with each file close.
