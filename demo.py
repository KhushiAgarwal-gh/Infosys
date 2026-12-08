from datetime import datetime
#task 1 created a log file
with open("demo.txt","w") as file:
    timestamp=datetime.now()
    file.write(f"log created on {timestamp}\n")

print("log file created successfull")

#task2:append 5 log entries

def add_logs():
    events=[
        "user logged in",
        "user viewed loging page",
        "user logged out",
        "systembackupcompleted",

    ]

    with open("demo.txt","a")as file:
        for event in events:
            timestamp=datetime.now()
            file.write(f"{event}-{timestamp}\n")

print("2. five log entries added")

add_logs()

# task 3 --  read the entire content of the system_log.txt and print it to the console:

with open("demo.txt","r") as file:
    content = file.read()
    print(content)
    

#task 4 read from 3rd log entry from eof
# Task 4: Read 3rd log entry from EOF

with open("demo.txt", "r") as file:
    # lines = file.readlines()

    # print(lines[-3])
    #method 2

    file.readline()
    file.readline()

    remaining_data=file.read()

    print(remaining_data)



    