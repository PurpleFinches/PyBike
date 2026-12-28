# Get Wheel RPM from flywheel
# Use RPM * "Gear Ratio" * Circumference * 60 = MPH

# Flywheel RPM = distance / (time in mins * circumference * Gear Ratio)
# from gpiozero import Button
from signal import pause
import time

pres_time = time.monotonic()
last_time = time.monotonic()
time_gap = pres_time - last_time


mph = 0
rpm = 0
distance = 0
clicks = 0


def click_plus():
    global clicks, pres_time, last_time, time_gap
    pres_time = time.monotonic()
    time_gap = pres_time - last_time
    last_time = time.monotonic()
    clicks += 1


def auto_pedal():
    click_plus()
    time.sleep(0.75)


# button = Button("BOARD11")
# button.when_pressed = click_plus


while True:
    print(f"MPH: {mph}     RPM: {rpm}      Clicks: {
          clicks}      Dist: {distance:.2f}mi time: {time_gap}\033[K", end="\r", flush=True)
    auto_pedal()
