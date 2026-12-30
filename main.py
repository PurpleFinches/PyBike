from gpiozero import Button
from signal import pause
from PySide6.QtCore import QSize, Qt
from PySide6.QtWidgets import (
    QHBoxLayout,
    QApplication,
    QMainWindow,
    QPushButton,
    QWidget,
)
import time
import sys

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

mph = 0
distance = 0
clicks = 0
start_time = time.monotonic()
last_time = time.monotonic()
rpm = 0


def click_plus():
    pres_time = time.monotonic()
    global clicks, last_time, rpm, distance, mph, time_elapsed

    clicks += 1
    rpm = 60 / (pres_time - last_time)
    distance = ((clicks * GEAR * W_CIRCUMFERENCE) / 1609.344)
    mph = ((rpm * GEAR * W_CIRCUMFERENCE * 60) / 1609.344)
    last_time = pres_time


button = Button("BOARD11", bounce_time=0.02)
button.when_pressed = click_plus


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("PyBike")

        layout = QHBoxLayout()

        btn1 = QPushButton("Start Run")
        btn1.setFixedSize(200, 120)
        btn2 = QPushButton("History")
        btn2.setFixedSize(200, 120)
        btn3 = QPushButton("Exit")
        btn3.setFixedSize(200, 120)

        layout.addWidget(btn1)
        layout.addWidget(btn2)
        layout.addWidget(btn3)

        layout.setContentsMargins(100, 0, 100, 0)
        layout.setSpacing(20)

        widget = QWidget()
        widget.setLayout(layout)
        self.setCentralWidget(widget)

        # btn1 = QPushButton("Start Run")
        # self.setFixedSize(QSize(40, 30))

        # self.setCentralWidget(btn1)


app = QApplication(sys.argv)

window = MainWindow()
window.show()

app.exec()


# while True:
#     time_elapsed = time.monotonic() - start_time
#
#     if time.monotonic() - last_time > 3:
#         rpm = 0
#         mph = 0
#
#     seconds = int(time_elapsed % 60)
#     minutes = int(time_elapsed/60) % 60
#     hours = int(time_elapsed/3600)
#     print(f"MPH: {mph}     RPM: {rpm}      Clicks: {
#           clicks}      Dist: {distance:.2f}mi time: {hours:02}:{minutes:02}:{seconds:02}\033[K", end="\r", flush=True)
#     time.sleep(0.25)
