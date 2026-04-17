# Lines that start with "#" are comments. Comment lines are not run as code.

# Download libraries for version 10.x
# https://circuitpython.org/libraries
# Copy the following files into your microcontroller drive's "CIRCUITPY/lib" folder
# - "hid" folder
# - "neopixel.mpy" file
# - "adafruit_pixelbuf.mpy" file

# Edit the "key_pins" code to change keyboard behaviour

import time
import board
from digitalio import DigitalInOut, Direction, Pull
import neopixel
import usb_hid
from adafruit_hid.keyboard import Keyboard
from adafruit_hid.keyboard_layout_us import KeyboardLayoutUS
from adafruit_hid.keycode import Keycode

# CHANGE THIS PART
# Set the pin pair for each key switch. Order does not matter
# The third item is what the key will type.
# Use a string in "quotes" to type a sequence of characters
# Use a [list, of, keycodes] to press individual keys instead
key_pins = [
    [ DigitalInOut(board.GP5), DigitalInOut(board.GP6),
      "Hello!" ],
    [ DigitalInOut(board.GP26), DigitalInOut(board.GP27),
      [ Keycode.SHIFT, Keycode.B ] ]
]

# set up LED
pixels = neopixel.NeoPixel(board.NEOPIXEL, 1)

# set up keyboard
time.sleep(1)
kbd = Keyboard(usb_hid.devices)
kbd_layout = KeyboardLayoutUS(kbd)

# initialize pins
for i in range(len(key_pins)):
    switch = key_pins[i][0]
    vcc = key_pins[i][1]
    switch.direction = Direction.INPUT
    switch.pull = Pull.DOWN
    vcc.direction = Direction.OUTPUT
    vcc.value = True

key_pressed = [False for _ in key_pins]

# main loop
while True:
    for i in range(len(key_pins)):
        switch = key_pins[i][0]
        entry = key_pins[i][2]
        # if key wasn't pressed down before, but now is:
        if switch.value and not key_pressed[i]:
            pixels.fill((0, 255, 0)) # light up!
            key_pressed[i] = True # remember that the key is pressed
            if isinstance(entry, str):
                kbd_layout.write(entry)
            else:
                kbd.press(*entry)
        elif not switch.value and key_pressed[i]:
            pixels.fill((0, 0, 0)) # light off
            key_pressed[i] = False # key is no longer pressed
            if not isinstance(entry, str):
                kbd.release(*entry) # release keys
    time.sleep(0.01)
