# from gpiozero import Button
from signal import pause
import time

# Stationary bikes don't use a real road speed (which is why they use wattage),
# so I'm using GEAR here to simulate 80RPM to read as about 15MPH. The GEAR is
# calculated from (15 * 1609.344) / (80 * 2.096 * 60) = ~2.4, where
# 1609.344 = meters per mile and 2.096 is the wheel circumference. This is
# about right at my bike's Tension level 3 of 8, but it's not accurate and
# doesn't respond to changes in tension. In the future, I'm going to hook up
# a magnetic encoder to the tension knob for tension and measure flywheel
# wattage to get an actual baseline.
GEAR = 2.4
# Wheel Circumference. I'm using 2.096m here as it's the "distance travelled"
# on a 700x23c road tire. These are all virtual measurements for the road bike.
W_CIRCUMFERENCE = 2.096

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
    global clicks, pres_time, last_time, time_gap, rpm, distance, mph, time_elapsed
    # Pull time out of the function so it doesn't only run when the flywheel is spinning
    pres_time = time.monotonic()
    time_gap = pres_time - last_time
    last_time = time.monotonic()
    time_elapsed = time.monotonic() - start_time

    clicks += 1
    rpm = 60 / time_gap
    distance = ((clicks * GEAR * W_CIRCUMFERENCE) / 1609.344)
    mph = ((rpm * GEAR * W_CIRCUMFERENCE * 60) / 1609.344)


def auto_pedal():
    click_plus()
    time.sleep(0.75)


# button = Button("BOARD11")
# button.when_pressed = click_plus


while True:
    seconds = int(time_elapsed % 60)
    minutes = int(time_elapsed/60) % 60
    hours = int(time_elapsed/3600)
    print(f"MPH: {mph}     RPM: {rpm}      Clicks: {
          clicks}      Dist: {distance:.2f}mi time: {hours:02}:{minutes:02}:{seconds:02}\033[K", end="\r", flush=True)
    auto_pedal()
