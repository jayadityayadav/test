 from machine import Pin
import time

# LED Pins
green = Pin(4, Pin.OUT)
yellow = Pin(5, Pin.OUT)
red = Pin(2, Pin.OUT)

# Push Button (GPIO15 -> Button -> GND)
button = Pin(15, Pin.IN, Pin.PULL_UP)

cycle_count = 0


def all_off():
    green.off()
    yellow.off()
    red.off()


def emergency_mode():
    print("EMERGENCY")

    all_off()

    # Immediate GREEN
    green.on()
    time.sleep(5)

    green.off()

    # Bonus: intersection clear
    red.on()
    print("RED (Intersection Clear)")
    time.sleep(2)

    red.off()


# Startup: all LEDs OFF
all_off()

while True:

    # Emergency button pressed?
    if button.value() == 0:
        emergency_mode()
        continue

    # Bonus: ALL OFF state
    print("ALL OFF")
    all_off()
    time.sleep(1)

    # GREEN
    print("GREEN")
    green.on()
    yellow.off()
    red.off()

    for _ in range(50):
        if button.value() == 0:
            emergency_mode()
            break
        time.sleep(0.1)
    else:

        # YELLOW
        print("YELLOW")
        green.off()
        yellow.on()
        red.off()

        for _ in range(20):
            if button.value() == 0:
                emergency_mode()
                break
            time.sleep(0.1)
        else:

            # RED
            print("RED")
            green.off()
            yellow.off()
            red.on()

            for _ in range(50):
                if button.value() == 0:
                    emergency_mode()
                    break
                time.sleep(0.1)
            else:
                cycle_count += 1
                print("Cycles completed:", cycle_count)

    all_off()