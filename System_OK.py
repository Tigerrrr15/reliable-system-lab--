import datetime

def write_log():
    timestamp = datetime.datetime.now().strftime("%d.%m.%Y %H:%M:%S")
    with open("system.log", "a") as log_file:
        log_file.write(f"System started at {timestamp}\n")

write_log()
print("System OK.")