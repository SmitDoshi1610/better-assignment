from alarm_clock.validation import validate_time


def test_valid_time():
    assert validate_time("08:30")


def test_invalid_hour():
    assert validate_time("25:00") is False


def test_invalid_minute():
    assert validate_time("12:75") is False