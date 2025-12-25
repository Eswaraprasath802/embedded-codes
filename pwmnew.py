import RPi.GPIO as GPIO
GPIO.setmode(GPIO.BCM)
GPIO.setup(13, GPIO.OUT)
p = GPIO.PWM(13, 1000)
p.start(1)
while 1:
	g=input("Enter the brightness:")
	p.ChangeDutyCycle(int(g))
p.stop()
GPIO.cleanup()