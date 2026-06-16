# Alarm Clock CLI

A command-line alarm clock built in Python.

## Features

- Add alarms
- List alarms
- Delete alarms
- Enable alarms
- Disable alarms
- Recurring alarms
- Persistent storage using JSON
- Cross-platform CLI

---

## Installation

```bash
git clone <repo-url>

cd alarm-clock-cli

pip install -r requirements.txt
```

---

## Create Alarm

```bash
python -m alarm_clock.cli add 07:00 --label Gym
```

Recurring:

```bash
python -m alarm_clock.cli add 08:00 --label Standup --recurring
```

---

## List Alarms

```bash
python -m alarm_clock.cli list
```

---

## Disable Alarm

```bash
python -m alarm_clock.cli disable 1
```

---

## Enable Alarm

```bash
python -m alarm_clock.cli enable 1
```

---

## Delete Alarm

```bash
python -m alarm_clock.cli delete 1
```

---

## Run Scheduler

```bash
python -m alarm_clock.cli run
```

Keep the process running.

---

## Run Tests

```bash
pytest
```

---

## Design Decisions

### Why JSON?

The application is intended for a single local user with a small number of alarms. JSON persistence is simpler than introducing SQLite and reduces operational complexity.

### Why Polling?

The scheduler checks alarms every second. Given the expected scale, polling is reliable, easy to understand, and avoids unnecessary dependencies.

### AI Usage

AI was used to:

- Refine requirements
- Generate architecture alternatives
- Identify edge cases
- Review test strategy

All generated outputs were manually reviewed and modified before inclusion.
