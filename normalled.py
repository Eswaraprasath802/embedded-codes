import RPi.GPIO as GPIO
GPIO.setmode(GPIO.BCM)
channel=[12,13,19]
for i in channel:
	GPIO.setup(i, GPIO.OUT)

try:
	while True:
		try:
			a=input("Enter the number between 0 to 7:")
			a=int(a)
			if a<0 or a>7:
				print("Wrong number! Try again.....")
			else:
				c=format(a,'03b')
				for i,g in enumerate(channel):
					print(i,g,c[i])
					GPIO.output(g, int(c[i]))
					
		except ValueError:
			print("The invalid value!!!!")
except KeyboardInterrupt:
	print("<<<<<<<<The code is exiting>>>>>>")
	GPIO.cleanup()
finally:
	GPIO.cleanup()


