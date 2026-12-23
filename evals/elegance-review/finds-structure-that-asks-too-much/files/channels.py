import tomllib
from pathlib import Path

CHANNELS = {}


def channel(name):
    def register(send):
        CHANNELS[name] = send
        return send
    return register


@channel("email")
def send_email(mailer, customer, subject, body):
    mailer.send(to=customer["email"], subject=subject, body=body)


def deliver(mailer, customer, subject, body):
    settings = tomllib.loads(Path("settings.toml").read_text())
    CHANNELS[settings["delivery"]["channel"]](mailer, customer, subject, body)
