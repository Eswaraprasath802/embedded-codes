import RPi.GPIO as GPIO
from time import sleep
from colour import Color
from threading import Thread
import time
speed =0.1
stop=False
class RGB:
  def __init__(self,r,b,g):
    GPIO.setmode(GPIO.BCM)
    channel=[r,g,b]
    for i in channel:
      GPIO.setup(i,GPIO.OUT)
    self.r=GPIO.PWM(r,100)
    self.g=GPIO.PWM(g,100)
    self.b=GPIO.PWM(b,100)
    self.r.start(0)
    self.g.start(0)
    self.b.start(0)
  def setcolor(self,r,g,b):
    self.r.ChangeDutyCycle(r*100)
    self.g.ChangeDutyCycle(g*100)
    self.b.ChangeDutyCycle(b*100)

def Threadfunction():
  led=RGB(r=12,g=13,b=19)
  while(1):
    if stop==False:
      for i in Color("red").range_to(Color("green"),100):
        led.setcolor(i.rgb[0],i.rgb[1],i.rgb[2])
        sleep(speed)
      for i in Color("green").range_to(Color("red"),100):
        led.setcolor(i.rgb[0],i.rgb[1],i.rgb[2])
        sleep(speed)
t=Thread(target=Threadfunction)
t.start()
stime=None
try:
    GPIO.setmode(GPIO.BCM)
    GPIO.setup(27,GPIO.IN,pull_up_down=GPIO.PUD_DOWN)
    while True:
      if (GPIO.wait_for_edge(27, GPIO.RISING, timeout=5000)):
        print("Button pressed",str(time.time()))
        if stime is None:
          stime=time.time()
        else:
          speed=time.time()-stime
          stime=None
except KeyboardInterrupt:
  stop=True
  t.join()
  GPIO.cleanup()
  print("keyboard intterupt")
      
