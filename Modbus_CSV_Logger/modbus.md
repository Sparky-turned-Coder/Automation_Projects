# Modbus > CSV project in Python

__What are we building here?__
    
    A script that connects to a Modbus device, reads values, and logs them to a CSV file over time.

__STEPS:__

### 1) Connection
    - Connect to a Modbus device
    - Likely:
        - IP address (Modbus TCP)
        - or serial (RTU)

_I suspect we will use Modbus TCP for this application_

### 2) Data Reading
    - Read registers (holding/input)
    - Example:
        - register 40001 > temperature
        - register 40002 > pressure

_I haven't decided on a particular device yet_

### 3) Data Formatting
    Raw Modbus data is usually:
        - integers
    You may need:
        - scaling (e.g., divide by 10)
        - combining registers (for floats)

### 4) CSV Logging
    Write rows like:
        timestamp, temperature, pressure
        2026-05-05 18:00:00, 72.5, 101.3

### 5) Loop/Timing
    - Run every X seconds
    - Example:
        - every 5 seconds
        - every minute

### 6) Error Handling (simple version)
    - If connection fails > retry
    - If read fails > skip and continue

## First version SCOPE

We are NOT building:
- a UI
- a dashboard
- a full SCADA system

We ARE building:
    
    "Log 1-3 registers to a CSV every few seconds"

That's it.

## Skeleton of the Program

This is the mental model we have:

    start Program
        connect to device
        open CSV file

        loop forever:
            read registers
            format values
            write to CSV
            wait X seconds

If we understand this, we can build it.

### 3 Key Decisions
1) TCP (IP address)
2) HVAV Room Sensor (measures temp/humidity)
3) 7 sec logging intervals (rapid detection of equipment failure is critical) #This is theoretical, as the response time of most sensors is not this fast, thus producing redundant data#

### Keep in mind
I said:
    
    rapid detection of equipment failure is critical

This is true-but in real systems:

    - Fast logging != fast detection
    - Detection usually comes from:
        - thresholds
        - alarms
        - logic (not just raw polling speed)

What we're building right now is:

   __data acquisition layer__, not the alarm system (yet)

### Final spec
- __Protocol:__ Modbus TCP
- __Device:__ HVAC room sensor (temp + humidity)
- __Interval:__ 7 seconds
- __Goal:__ Detect abnormal conditions over time

## Now, let's refine our Program Structure
We're going to slightly upgrade our earlier skeleton.

Instead of:

    read > log > wait

Think:

    connect once

    loop:
        read temperature register
        read humidity register
        timestamp it
        write to CSV
        wait 7 seconds

## One Last Detail

__Modbus requires:__

1) IP address
    Example:

        192.168.1.50

2) Unit ID (Modbus slave ID)
    Usually:

        1

3) Register addresses

This is the big one.

For example (hypothetical):

__DATA__            __REGISTER__
temperature             40001
humidity                40002

_We don't have actual register addresses from a real device, so we will simulate this_

### CSV Formatting

For this simple exercise, we're keeping it basic:

    timestamp, temp, humidity
    2026-05-05 18:00:00, 72.5, 45.2

Also, for this exercise, we will just append new data to a single CSV file.

## Think through the code

1) Time
    In python, we will use __datetime.now()__ function from the datetime module

2) File Handling
    In python, we will use __open()__ with "a" in a __with__ statement

3) Sleeping (for our 7 second interval)
    In python, we will use the __time.sleep()__ function

4) Simulation
    We will use a random number generator, passing parameters that will allow it to generate from realistic ranges

## Build it

1) Imports 
    
    Modules needed:
        - datetime
        - random
        - time
    
2) Infinite loop

    We want the program to run forever, so we would use:
        - while(True)  loop

3) Simulated values
    
    Defining our realistic ranges:  
        - Temperature: random.random(68 - 75) #in fahrenheit
        - Humidity: random.random(40 - 60) #in percent

4) Timestamp Formatting

    Convert the current time into a readable string:
        
        from datetime import datetime

        # get current time
        time_now = datetime.now()

        # convert to readable string: "2026-05-05 18:00:00"
        readable_time = time_now.strftime("%Y-%d-%m %H:%M:%S")
        
5) Writing the row

    We're appending to a CSV file
        If we have:
            - timestamp
            - temp
            - humidity
        How would we combine them into one line of text to write?
            
            import CSV
            
            # your 3 variables
            timestamp = "2026-05-05 18:00:00"
            temp = "68.5" #fahrenheit
            humidity = "42" #percent

            # open the file in append mode ('a')
            with open('my_log.csv', mode='a', newline='') as file:
                writer = csv.writer(file)  # create a writer object

                # append the variables as a single row
                writer.writerow([timestamp, temp, humidity])

### Next, we will make a modbus server


