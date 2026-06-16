from alarm_clock.models import Alarm


def test_alarm_creation():

    alarm = Alarm(
        id=1,
        time="07:00",
        label="Gym"
    )

    assert alarm.id == 1
    assert alarm.time == "07:00"