# Options

**Options** is the last mode on the main menu. It chooses how the plane is steered: with the control pad, or by tilting the Game Boy Advance. Choosing TILT MOTION shows a calibration prompt: "HOLD GAMEBOY FLAT AND PRESS A OR START", with a note underneath, "Press select when playing to re-centre at any time".

Tilt steering needs a tilt sensor in the cartridge, which the GBA itself doesn't have. The build's tilt code is complete: every frame, `sys_read_tilt` reads a two-axis accelerometer mapped into the cartridge's address space (at `0x0E008000`). It starts a new reading by writing two set values there, the way Nintendo's own tilt cartridge of the time worked. It measures how far the console leans, not how fast it turns. The calibration prompt stores the resting position. In a race, leaning the console left or right steers, leaning it forward or back makes the plane dive or climb, and Select resets the resting position. The control pad no longer steers in tilt mode. A flag in the code can reverse the steering direction.

Tilt steering works in the build. It was tested by emulating the tilt sensor in mGBA. The emulator only switches the sensor on for games it knows have one, so for this build it had to be turned on by hand.

A Japanese version of the calibration prompt (`jap_warning`) is in the ROM but unused.


---
*Categories: Modes* · [Home](Home.md)
