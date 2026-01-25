# Tests for scheduler.py

def test_schedule_event():
    assert schedule_event("Test Event") == "Scheduled Test Event"