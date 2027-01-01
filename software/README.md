# Mew companion | supervised prototype

Start in Companion with Python 3.10 or newer. Run python mew.py for an accelerated sensor simulation, then python test_mew.py for regression tests. Neither needs any packages or connected hardware. demo.jsonl and tests.txt record the local run. The JSON output gives desired angles in degrees. No motors are driven by default.

## What the companion does

The camera is stationary in the lower button. A frontal face detector follows a nearby face without storing identities. A filtered velocity estimate leads its apparent position by 150 ms, capped to avoid overreaction. A down-and-up face movement can prompt a nod. A larger face can elicit a curious tilt. These image cues can be fooled by bending, camera shake or switching between people.

A short rise in microphone level prompts a listening tilt. A single microphone cannot locate the speaker. With a local English Vosk model, hello, yes, wake up or mew prompt a greeting and stop or rest requests a neutral pose. Those are ordinary behaviour cues, never an emergency stop. The optional session memory counts whether a nod follows a listening or greeting response within 3.2 s. After at least three trials, a smoothed likelihood of 75 percent triggers a small anticipatory tilt. It forgets on exit. It cannot read feelings or predict intent. No images or audio are written to disk by the program. The ToF is reserved in CAD and not read by this version.

## Live sensing with motor output off

1. On a desktop with a USB webcam, create a Python environment and use python -m pip install -r requirements.txt. For speech commands also install vosk and supply a compatible unpacked English model folder. No model is bundled.
2. On a Radxa, first confirm a real preview, not a test source, with the installed camera driver. For a GStreamer CSI pipeline use the system OpenCV build with GStreamer, numpy and OpenCV cascade data instead of installing the pip OpenCV wheel. Provide the complete tested pipeline string ending in videoconvert ! video/x-raw,format=BGR ! appsink drop=true max-buffers=1 as --camera. A camera index works only if the driver exposes usable frames. The board image and mixer routing are hardware specific.
3. Install PortAudio and sounddevice for the microphone. Use python -m sounddevice to identify the input. Confirm 16 kHz mono capture. Reserve the camera and mic for this process. Use python mew.py --live --camera 0 with optional --mic INDEX, --rotate 90 and --vosk PATH. Rotation is counterclockwise. Check the JSON while moving left/right, looking up, nodding, leaning closer, speaking and leaving the frame. The program outputs movement requests but does not command servos in this mode. Calibrate framing at the actual desk height. No video window is required.
4. Servo noise can trigger the mic. Test the pickup with the cover on. Provide an acoustic vent or external microphone if muffled. Speech is a small optional command vocabulary, not a conversation engine.

## HD-1910 adapter | unverified on hardware

Keep the head supported, canopy removed and physical power cutoff accessible. First test with unloaded servos. The software watchdog is best effort. A host crash, blocked driver or broken connection can leave torque on, and releasing torque can let the head fall. Do not leave it unattended.
Use an isolated, verified half-duplex Feetech TTL adapter or a confirmed compatible HAT. Stop competing controller services. This is not a drop-in replacement for robotd or a Dynamixel interface. Confirm 1 Mbps STS-compatible protocol, position mode register 33 equal to zero, little-endian single-turn values, status replies to writes, no adapter echo and 4096 ticks/rev against the actual firmware. Firmware variations require checking. No calibration or EEPROM writes are performed.
Copy calibration.example.json to local.json. Fill the port and three verified unique IDs only. With torque off, python mew.py --read local.json reads position, voltage and temperature. Confirm the readings independently. Never assume 2048 or the duck's angles. Determine measured centre ticks, sign and conservative inner limits per axis with physical stops and wire bends outside the range. Do not use a range that wraps through zero. Positive pitch should look up, positive yaw toward image left and positive roll tilt. Check combined poses and the actual load under supervision before declaring bench_verified true.
For a qualified supervised test only, python mew.py --live --arm local.json uses the live inputs above. It requires initial position within 12 counts of the centre and torque off. The experimental adapter requests torque release on ordinary exit, stale input, communication fault or tracking fault. It checks voltage between 6.0 and 8.2 V and temperature below 55 C. These conservative software checks are not supply specifications. Keep an independent physical cutoff. Ctrl+C exits. Do not enable on unverified hardware.

Reference for the replica registers and hinge conventions
https://github.com/fanhao375/microduck-replica
https://docs.radxa.com/en/zero/zero3/accessories/camera
