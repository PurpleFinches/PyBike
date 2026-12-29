# from gpiozero import Button
from signal import pause
import time

# There isn't a real road speed to use so I used AI to average out a "realistic"
# target of (15 * 1609.344) / (80 * 2.096 * 60) = ~2.4, where 1609.344 is meters
# in one mile, 15 is MPH, 80 is RPM, and 2.096 is the flywheel circumference.
# This matches my own bike's tension around setting 3, though it's not
# completely accurate. In the future, I'm going to hook up a magnet encoder to
# the tension knob and measure flywheel wattage to get an actual baseline.
GEAR = 2.4
# Flywheel Circumference. I'm using 2.096m here since it's the standard
# measurement for a 700x23c road tire.
FW_CIRCUMFERENCE = 2.096

start_time = time.monotonic()
pres_time = time.monotonic()
last_time = time.monotonic()
time_gap = pres_time - last_time
time_elapsed = 0

rpm = 0
mph = 0
distance = 0
clicks = 0


def click_plus():
    global clicks, pres_time, last_time, time_gap, rpm, distance, mph, start_time, time_elapsed
    pres_time = time.monotonic()
    time_gap = pres_time - last_time
    last_time = time.monotonic()
    time_elapsed = time.monotonic() - start_time

    rpm = 60 / time_gap
    distance = ((clicks * GEAR * FW_CIRCUMFERENCE) / 1609.344)
    mph = ((rpm * GEAR * FW_CIRCUMFERENCE * 60) / 1609.344)

    clicks += 1


def auto_pedal():
    click_plus()
    time.sleep(0.75)


# button = Button("BOARD11")
# button.when_pressed = click_plus


while True:
    print(f"MPH: {mph}     RPM: {rpm}      Clicks: {
          clicks}      Dist: {distance:.2f}mi time: {time_elapsed}\033[K", end="\r", flush=True)
    auto_pedal()
