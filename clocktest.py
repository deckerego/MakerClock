import time
import datetime
import board
import busio
from adafruit_ht16k33 import segments

i2c = busio.I2C(board.SCL, board.SDA)
display = segments.BigSeg7x4(i2c)
display.brightness = 0.5
display.fill(False)

def animate_digit(index, digit, frame=8):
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
        animate_digit(0, now.hour // 10)
        animate_digit(1, now.hour % 10)
        animate_digit(2, now.minute // 10)
        animate_digit(3, now.minute % 10)
        display.top_left_dot = now.hour >= 12

    display._setindicator(0, True) #FIXME is there a public method?
    time.sleep(10)

