import argparse
import json
import os
import time
from datetime import datetime

FILE_NAME = "alarms.json" # this is the file name we'll try to create for storage

# load all alarms
def load_alarms():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w") as file:
            json.dump([], file)
        return []
    
    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    except (json.JSONDecodeError, FileNotFoundError):
        return []
    
# save alarm
def save_alarms(alarms):
    with open(FILE_NAME, "w") as file:
        json.dump(alarms, file, indent=2)

def is_valid_time(time_taken):
    try:
        datetime.strptime(time_taken, "%H:%M")
        return True
    except ValueError:
        return False
    

# add an alarm
def add_alarm(alarm, label):
    if not is_valid_time(alarm):
        print("Invalid time format. Use HH:MM")
        return
    
    alarms = load_alarms()
    alarm = {
        "id": max(
            [alarm["id"] for alarm in alarms],
            default=0
        ) + 1,
        "time": alarm,
        "label": label
    }

    alarms.append(alarm)
    save_alarms(alarms)

    print(
        f'Added alarm [{alarm["id"]}]'
        f'{alarm["time"]}'
        f'{alarm["label"]}'
    )

# list all alarms
def list_alarms():
    alarms = load_alarms()

    if not alarms:
        print("No alarms configured")
        return
    
    for alarm in alarms:
        label = (
            f' ({alarm["label"]})'
            if alarm["label"] else ""
        )

        print(
            f'[{alarm["id"]}]'
            f'[{alarm["time"]}]'
            f'{label}'
        )

# remove an alarm
def remove_alarm(id):
    alarms = load_alarms()

    filtered = [
        alarm for alarm in alarms if alarm["id"] != id
    ]

    if len(filtered) == len(alarms):
        print("Alarm not found")
        return
    
    save_alarms(filtered)
    print("Alarm removed...")

def run_alarm_loop():
    print("Alarm watcher started")
    print("Press Ctrl + C to stop")

    triggered = set()
    try:
        while True:
            curr = datetime.now().strftime("%H:%M")
            alarms = load_alarms()
            for alarm in alarms:
                key = (f'{alarm["id"]} - {curr}')
                
                if (alarm["time"] == curr and key not in triggered):
                    print("\n============")
                    print("Alarm triggered")

                    print("==============\n")
                    triggered.add(key)
                
                time.sleep(1)
    except KeyboardInterrupt:
        print("\nStopping alarm watcher")

def main():
    parser = argparse.ArgumentParser(description="CLI Alarm Clock")
    subparsers = parser.add_subparsers(dest="command")
    add_parser = subparsers.add_parser("add", help="Add alarm")
    add_parser.add_argument("time")
    add_parser.add_argument("label", nargs="?", default="")
    subparsers.add_parser("list", help="List alarms")
    remove_parser = subparsers.add_parser("remove", help="Remove alarm")
    remove_parser.add_argument("id", type=int)
    subparsers.add_parser("run", help="Run watcher")

    args = parser.parse_args()

    if args.command == "add":
        add_alarm(args.time, args.label)
    elif args.command == "list":
        list_alarms()
    elif args.command == "remove":
        remove_alarm(args.id)
    elif args.command == "run":
        run_alarm_loop()
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
