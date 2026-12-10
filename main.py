import time
import datetime
import board
import busio
from dotenv import dotenv_values
from adafruit_ht16k33 import segments

config = dotenv_values()
TWELVE_HOUR = config['HOUR_FORMAT'] == '12' if 'HOUR_FORMAT' in config else False
BRIGHTNESS = float(config['BRIGHTNESS']) if 'BRIGHTNESS' in config else 0.5

i2c = busio.I2C(board.SCL, board.SDA)
display = segments.BigSeg7x4(i2c)
display.brightness = BRIGHTNESS
display.fill(False)

def animate_digit(index, digit, frame=8):
    if digit is None:
        display.set_digit_raw(index, 0)
        return

    bitmask_next = segments.NUMBERS[digit]
    bitmask_frame = bitmask_next >> frame
    display.set_digit_raw(index, bitmask_frame)
    if frame == 0: return
    time.sleep(0.03)
    animate_digit(index, digit, frame - 1)

last_minute = -1
while True:
    now = datetime.datetime.now()
    if last_minute != now.minute:
        last_minute = now.minute

        hour = now.hour
        if TWELVE_HOUR:
            display.top_left_dot = now.hour >= 12
            hour = now.hour if now.hour <= 12 else now.hour % 12
        hour_tens = hour // 10

        animate_digit(0, None if TWELVE_HOUR and not hour_tens else hour_tens)
        animate_digit(1, hour % 10)
        animate_digit(2, now.minute // 10)
        animate_digit(3, now.minute % 10)

    display._setindicator(0, True) #FIXME is there a public method?
    time.sleep(1.0)

