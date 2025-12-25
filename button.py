import RPi.GPIO as GPIO
import time
GPIO.setmode(GPIO.BCM)
GPIO.setup(27,GPIO.IN)
GPIO.setup(27, GPIO.IN, pull_up_down=GPIO.PUD_DOWN)
try:
  while True:
    if (GPIO.wait_for_edge(27, GPIO.RISING, timeout=5000)):
      print("Button pressed",str(time.time()))
    if (GPIO.wait_for_edge(27, GPIO.FALLING, timeout=5000)):
      print("Button not pressed",str(time.time()))
      

except KeyboardInterrupt:
  print("\nThe code is exited")
