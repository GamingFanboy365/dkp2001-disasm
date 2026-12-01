# Options

**Options** is the last mode on the main menu. It chooses how the plane is steered: with the control pad, or by tilting the Game Boy Advance. Choosing tilt shows a calibration prompt asking the player to hold the console level and press A or START; the build has a code module for reading tilt (`sys_tilt.s`).

Tilt steering needs a tilt sensor in the cartridge, which the GBA itself doesn't have. The build's tilt code is complete: every frame, `sys_read_tilt` reads a two-axis accelerometer mapped into the cartridge's address space (at `0x0E008000`). It starts a new reading by writing two set values there, the way Nintendo's own tilt cartridge of the time worked. It measures how far the console leans, not how fast it turns. The calibration prompt stores the resting position. In a race, a tilt-steering player's plane is steered by how far the console leans from that position, Select resets the resting position, and a flag can reverse the direction. A Japanese version of the calibration prompt (`jap_warning`) is in the ROM but unused.


---
*Categories: Modes* · [Home](Home.md)
