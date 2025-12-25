from gpiozero import LED
from time import sleep

# Use GPIO 18 (Physical Pin 12)
led = LED(18)

print("💡 LED will blink. Press Ctrl+C to stop.")

try:
    while True:
        led.on()
        print("✅ ON")
        sleep(1)
        led.off()
        print("❌ OFF")
        sleep(1)
except KeyboardInterrupt:
    print("\n👋 Goodbye!")
finally:
    led.close()   