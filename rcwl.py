import RPi.GPIO as GPIO
import time
from ratelimit import limits
import os

DEVICE_ID='Raspberry-Cam'
STORAGE_LOCATION='motion_captures'
if not os.path.exists(STORAGE_LOCATION):
        os.mkdir(STORAGE_LOCATION)

GPIO.setmode(GPIO.BCM)
GPIO.setup(2, GPIO.IN, pull_up_down=GPIO.PUD_DOWN)


@limits(calls=1,period=1)
def take_picture():
    print('pictured captured')
    uuid=str(os.popen("cat /proc/sys/kernel/random/uuid").read()).strip()
    os.system('raspistill -t 250 -q 100 -ex nightpreview -o '+STORAGE_LOCATION+'/'+uuid+'.jpg')
    print("Done")


try:
    while True:
        if GPIO.input(2) == 1:
            print("The motion is not detected")
        else:
            print("The motion is  detected")
            take_picture()
        time.sleep(0.5)
except KeyboardInterrupt:
    GPIO.cleanup()
