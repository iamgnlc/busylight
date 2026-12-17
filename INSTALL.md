# BusyLight

## Required software

From `dietpi-software` install:

- python3
- git

Clone repo in `/opt/busylight`.

Read `README.md`.

## Disable Wifi power save

Create:

```bash
nano /etc/systemd/system/wifi-powersave-off.service
```

Add:

```ini
[Unit]
Description=Disable WiFi power saving
After=networking.service
Wants=networking.service

[Service]
Type=oneshot
ExecStart=/usr/sbin/iw dev wlan0 set power_save off
RemainAfterExit=yes

[Install]
WantedBy=multi-user.target
```

Enable it:

```bash
systemctl daemon-reload
systemctl enable wifi-powersave-off.service
systemctl start wifi-powersave-off.service
```

Verify

```bash
iw dev wlan0 get power_save
```

Expected:

```bash
Power save: off
```

Reboot and check again:

```bash
reboot
```

After reconnecting:

```bash
iw dev wlan0 get power_save
```

It should still report off.
