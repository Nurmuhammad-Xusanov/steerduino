# steerduino

First prototype for driving an RC steering servo and DC motor with a PXN V10 Ultra wheel over an Arduino Nano and Python.

The newer version with an ESP32, CRC8 binary protocol, FreeCAD chassis, and ESP32-CAM FPV lives in [steerlink](https://github.com/Nurmuhammad-Xusanov/steerlink).

## How it works

`main.py` reads the wheel steering axis (`0`) and gas pedal axis (`2`) via `pygame`, then sends packets like `S90;V120\n` over serial at `115200` baud (`/dev/ttyUSB0`).

The Arduino sketch (`src/main.cpp`) parses each line, writes the angle to a servo on pin `9`, and drives PWM throttle on pin `3` with direction pins `4` and `5`.

## Build and run

```bash
pio run -t upload
python3 main.py
```

Requires `pygame` and `pyserial`.
