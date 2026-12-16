# Busylight

Python server to run on a RPi with a 4×8 RGB LED hat model WS2812B.

## Production setup (on the Raspberry Pi)

```bash
python3 -m venv venv
./venv/bin/pip install -r requirements.txt
./venv/bin/gunicorn -c gunicorn.conf.py wsgi:app
```

The server listens on `0.0.0.0:5000`. Gunicorn uses one worker with four
threads, because the LED strip must be controlled by one process only.

### Run on boot with systemd

```bash
sudo cp busylight.service /etc/systemd/system/
sudo systemctl daemon-reload
sudo systemctl enable --now busylight
sudo systemctl status busylight
```

View logs:

```bash
journalctl -u busylight -f
```

## Run in Development:

```bash
sudo python3 busylight.py
```

## utils

### `utils/send.py`

Shell script to send command to the server via terminal.

e.g.:

```bash
python3 utils/send.py busy
```

### `utils/msg.py`

Display a scrolling message.

e.g.:

```bash
sudo python3 utils/msg.py --text=GNLC --color=#00ff00 --rotate
```
