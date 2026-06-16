import typer

from alarm_clock.models import Alarm
from alarm_clock.storage import AlarmStorage
from alarm_clock.validation import validate_time
from alarm_clock.scheduler import AlarmScheduler

app = typer.Typer()


@app.command()
def add(
    time: str,
    label: str = "",
    recurring: bool = False
):

    if not validate_time(time):
        typer.echo("Invalid time. Use HH:MM format.")
        raise typer.Exit()

    alarms = AlarmStorage.load_alarms()

    alarm = Alarm(
        id=AlarmStorage.next_id(),
        time=time,
        label=label,
        recurring=recurring
    )

    alarms.append(alarm)

    AlarmStorage.save_alarms(alarms)

    typer.echo(f"Alarm created with ID {alarm.id}")


@app.command()
def list():

    alarms = AlarmStorage.load_alarms()

    if not alarms:
        typer.echo("No alarms found.")
        return

    for alarm in alarms:

        typer.echo(
            f"[{alarm.id}] "
            f"{alarm.time} "
            f"{alarm.label} "
            f"Enabled={alarm.enabled} "
            f"Recurring={alarm.recurring}"
        )


@app.command()
def delete(alarm_id: int):

    alarms = AlarmStorage.load_alarms()

    alarms = [
        alarm
        for alarm in alarms
        if alarm.id != alarm_id
    ]

    AlarmStorage.save_alarms(alarms)

    typer.echo("Alarm deleted.")


@app.command()
def enable(alarm_id: int):

    alarms = AlarmStorage.load_alarms()

    for alarm in alarms:
        if alarm.id == alarm_id:
            alarm.enabled = True

    AlarmStorage.save_alarms(alarms)

    typer.echo("Alarm enabled.")


@app.command()
def disable(alarm_id: int):

    alarms = AlarmStorage.load_alarms()

    for alarm in alarms:
        if alarm.id == alarm_id:
            alarm.enabled = False

    AlarmStorage.save_alarms(alarms)

    typer.echo("Alarm disabled.")


@app.command()
def run():
    AlarmScheduler.run()


if __name__ == "__main__":
    app()