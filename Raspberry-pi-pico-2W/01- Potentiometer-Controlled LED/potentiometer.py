from machine import Pin
from time import sleep
import machine

redLed = 15
yellowLed = 14
greenLed = 13

led1 = Pin(redLed,Pin.OUT)
led2 = Pin(yellowLed,Pin.OUT)
led3 = Pin(greenLed,Pin.OUT)

potValue = 26
potCacl = machine.ADC(potValue)

while True:
    potValue = potCacl.read_u16()
    myVal = (100/65103)*potValue-(100*432/65103)
    print(myVal)
    sleep(.1)

    if myVal < 80:
        led1.value(1)
        led2.value(0)
        led3.value(0)
    if myVal >= 80:
        led1.value(0)
        led2.value(1)
        led3.value(0)
    if myVal >= 95:
        led1.value(0)
        led2.value(0)
        led3.value(1)
