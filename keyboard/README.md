# Flash CircuitPython

[Also see the documentation on adafruit](https://learn.adafruit.com/welcome-to-circuitpython/installing-circuitpython)

1. Plug in the RP2040-Zero micrcontroller with a usbc data cable. It should show up as an external drive in your file system called `RPI-RP2`.

2. [Download the CircuitPython `.uf2` file](https://circuitpython.org/board/waveshare_rp2040_zero/)

3. Drag and drop the `.uf2` file onto the `RPI-RP2`

4. The `RPI-RP2` drive should now be replaced by a drive called `CIRCUITPY`

# Installing libraries

1. [Download the library bundle for 10.x](https://circuitpython.org/libraries)

2. Extract the `lib` folder from the downloaded bundle.

3. From the extracted `lib` folder, copy the `hid` folder, `neopixel.mpy` file, and `adafruit_pixelbuf.mpy` file into the `CIRCUITPY` drive's own `lib` folder.

# Setting up the code

1. [Copy the code here](./code.py) into `CIRCUITPY/code.py`

2. Set the `key_pins` variable to the correct GPIO pin numbers for your build.

3. Edit the code to make the keys behave as you want!