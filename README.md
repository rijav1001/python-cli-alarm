# AI-assisted thinking:

Prompt used:
"I am building a Python CLI Alarm clock app in 30 minutes, help me refine minimal requirements and minimal architecture for it, keeping in mind no UI, no database, with assumptions of support for multiple alarms, local timezone used, and data storage in a JSON. For the current scope let's say we'll have add alarm, list alarms, remove alarm and run alarm watcher functionality. Structure I am thinking is a simple alarm.py file with all code considering the time constraint."

# Python CLI Alarm Clock

A lightweight command-line alarm clock application built in Python with JSON-based persistence and local timezone support.

## Features

- Add alarms
- List alarms
- Remove alarms
- Run an alarm watcher process
- Supports multiple alarms
- Persistent storage using JSON
- Uses local system timezone

## Assumptions

- Time format: `HH:MM` (24-hour)
- Local machine timezone is used
- Alarm precision is minute-level
- No recurring alarms
- No snooze functionality
- Alarm notifications are console-based
- Single watcher process expected
- All stored alarms are considered active

## Project Structure

```text
python-cli-alarm/
├── alarm.py
├── alarms.json (we'll try to auto-create this)
└── README.md
```

## Requirements

- Python 3.x
- No external dependencies
- Uses only Python standard library modules

## Usage

### Add Alarm

```bash
python alarm.py add 07:30 "Gym"
```

### List Alarms

```bash
python alarm.py list
```

### Remove Alarm

```bash
python alarm.py remove 1
```

### Start Alarm Watcher

```bash
python alarm.py watch
```

## Alarm Storage Format

Stored in `alarms.json`:

```json
[
  {
    "id": 1,
    "time": "07:30",
    "label": "Gym"
  },
  {
    "id": 2,
    "time": "09:00",
    "label": "Meeting"
  }
]
```

## Supported Commands

| Command | Description |
|---------|-------------|
| `add` | Add a new alarm |
| `list` | Show all alarms |
| `remove` | Delete an alarm using ID |
| `watch` | Start alarm watcher process |

## Design Decisions

- Single-file architecture for simplicity and faster development
- JSON used instead of a database for lightweight persistence
- Local timezone only to avoid timezone conversion complexity
- Multiple alarms supported through unique IDs
- Minute-level checks for reduced complexity

## Future Improvements

- Recurring alarms
- Sound notifications
- Snooze support
- Disable/enable alarms
- Timezone configuration
- Better scheduling precision
- Separate modules for scalability
```