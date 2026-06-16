import json
import os

from alarm_clock.models import Alarm

FILE_NAME = "alarms.json"


class AlarmStorage:

    @staticmethod
    def load_alarms():

        if not os.path.exists(FILE_NAME):
            return []

        with open(FILE_NAME, "r") as f:
            data = json.load(f)

        return [Alarm(**alarm) for alarm in data]

    @staticmethod
    def save_alarms(alarms):

        with open(FILE_NAME, "w") as f:
            json.dump(
                [alarm.to_dict() for alarm in alarms],
                f,
                indent=4
            )

    @staticmethod
    def next_id():

        alarms = AlarmStorage.load_alarms()

        if not alarms:
            return 1

        return max(a.id for a in alarms) + 1