import time

from datetime import datetime

from alarm_clock.storage import AlarmStorage
from alarm_clock.audio import play_alarm


class AlarmScheduler:

    @staticmethod
    def run():

        print("Alarm scheduler started...")

        triggered = set()

        while True:

            now = datetime.now().strftime("%H:%M")

            alarms = AlarmStorage.load_alarms()

            for alarm in alarms:

                if (
                    alarm.enabled
                    and alarm.time == now
                    and alarm.id not in triggered
                ):

                    print()
                    print("=" * 50)
                    print(f"Alarm #{alarm.id}")
                    print(f"Label: {alarm.label}")
                    print(f"Time : {alarm.time}")
                    print("=" * 50)

                    play_alarm()

                    triggered.add(alarm.id)

                    if not alarm.recurring:
                        alarm.enabled = False

            AlarmStorage.save_alarms(alarms)

            if datetime.now().strftime("%H:%M") != now:
                triggered.clear()

            time.sleep(1)