# MakerClock
Software to let a Raspberry Pi Zero W live on as a smart alarm clock


# Construction

## Printed Case

https://www.printables.com/model/764024-digital-clock/

## Assembly

https://learn.adafruit.com/digital-clock-with-circuitpython/

## Audio Setup

### Adafruit Stereo Speaker Bonnet
https://learn.adafruit.com/adafruit-speaker-bonnet-for-raspberry-pi/raspberry-pi-usage

### Adafruit MAX98357 I2S + Amplifier Breakout Board
https://learn.adafruit.com/adafruit-max98357-i2s-class-d-mono-amp/raspberry-pi-wiring

## Display Setup

https://learn.adafruit.com/adafruit-led-backpack/0-dot-56-seven-segment-backpack-python-wiring-and-setup

## Cheap Rotary Encoder

https://community.microcenter.com/kb/articles/640-inland-rotary-encoder-module


# Installation

## Services

1. cp systemd/* /etc/systemd/system/
1. sudo systemctl daemon-reload
1. sudo systemctl enable makerclock.service
1. sudo systemctl start makerclock.service

## Software Dependencies



## Running Notes

```
python3 -m venv ./clock --system-site-packages
source clock/bin/activate
pip install adafruit-circuitpython-ht16k33 adafruit-python-shell rpi.lgpio dotenv
```


# Developer Notes

https://github.com/adafruit/Adafruit_CircuitPython_HT16K33/blob/main/adafruit_ht16k33/segments.py
