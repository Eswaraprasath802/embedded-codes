# import RPi.GPIO as GPIO
# from time import sleep
# GPIO.setmode(GPIO.BCM)
# GPIO.setup(27, GPIO.OUT)
# while True:
# 	print("The led is turning on..")
# 	GPIO.output(27, GPIO.HIGH)
# 	sleep(1)
# 	print("The led is  turning off..")
# 	GPIO.output(27, GPIO.LOW)
# 	sleep(1)
# 	GPIO.cleanup()
import RPi.GPIO as GPIO
import time

SENSOR_PIN = 17  # GPIO17 = Pin 11

GPIO.setmode(GPIO.BCM)
GPIO.setup(SENSOR_PIN, GPIO.IN, pull_up_down=GPIO.PUD_DOWN)

print("RCWL-0516 Motion Sensor Running...")

try:
    while True:
        channel = GPIO.wait_for_edge(SENSOR_PIN, GPIO.RISING, timeout=5000)
        if channel is None:
            print("⏳ No Motion (timeout)")
        else:
            print("⚡ Motion Detected!")
except KeyboardInterrupt:
    GPIO.cleanup()
