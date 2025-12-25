import RPi.GPIO as GPIO
from time import sleep, time

GPIO.setwarnings(False)
GPIO.setmode(GPIO.BCM)

TRIG = 22
ECHO = 27

GPIO.setup(TRIG, GPIO.OUT)
GPIO.setup(ECHO, GPIO.IN)

GPIO.output(TRIG, GPIO.LOW)
sleep(2) 

try:
    while True:
        GPIO.output(TRIG, GPIO.HIGH)
        sleep(0.00001)
        GPIO.output(TRIG, GPIO.LOW)

        while GPIO.input(ECHO) == 0:
            start = time()

        while GPIO.input(ECHO) == 1:
            stop = time()
            
        pulse = stop - start
        distance = (pulse * 34300) / 2
        print(f"Distance: {distance:.2f} cm")
        sleep(0.05)

except KeyboardInterrupt:
    GPIO.cleanup()
