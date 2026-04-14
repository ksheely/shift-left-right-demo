import datetime

def log_event(message):
    with open("app.log", "a") as f:
        f.write(f"{datetime.datetime.now()} - {message}\n")
