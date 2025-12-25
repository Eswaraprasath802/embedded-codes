import RPi.GPIO as GPIO
from time import sleep
GPIO.setmode(GPIO.BCM)
GPIO.setup(19, GPIO.OUT)
GPIO.setup(13, GPIO.OUT)
GPIO.setup(12, GPIO.OUT)
p = GPIO.PWM(19, 100)
g = GPIO.PWM(12, 1000)
h = GPIO.PWM(13, 1000)
p.start(100)
g.start(100)
h.start(100)
d=1
try:
	for i in range(1,101):
		for j in range(1,101):
			for k in range(1,101):
				p.ChangeDutyCycle(k)
				print("changing ",d)
				d+=1
				g.ChangeDutyCycle(j)
				h.ChangeDutyCycle(i)
			
except KeyboardInterrupt:
	print("Exiting without finshed")
	GPIO.cleanup()

finally:
	p.stop()
	g.stop()
	h.stop()
	print("one million colours are completed !!!......")
	GPIO.cleanup()
