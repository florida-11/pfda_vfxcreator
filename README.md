# Particle Imagineer

## Demo

Demo Video:(https://youtu.be/2_TGQPldUL4)

## GitHub Repository

GitHub Repo: https://github.com/florida-11/pfda_vfxcreator

## Description

Particle Imagineer is an interactive 2D visual effects creation tool developed using Python and Pygame. The program allows digital artists and game developers to experiment with different particle effects, color palettes, particle sizes, and lifetimes in real time. Its purpose is to provide a simple environment for exploring visual effects before implementing them into larger digital art or game development projects.

## Features

- **Spark Burst:** Generates an outward-moving explosion of particles when the user clicks.
- **Magic Aura:** Generates particles around the mouse cursor.
- **Trail Painter:** Generates fading particle trails that follow mouse movement.
- **Color Palettes:** Allows users to switch between four different color palettes.
- **Particle Customization:** Allows users to adjust particle size and lifetime.
- **Controls Interface:** Displays the selected effect, current settings, and available keyboard shortcuts.
- **Image and Video Export:** Allows users to save screenshots, record numbered PNG image sequences, and export three-second MP4 animations.

## Installation

Install the required third-party libraries by running:

`python -m pip install -r requirements.txt`

Navigate to the src folder and launch the program:

`python project.py`

## Controls

1 - Spark Burst
2 - Magic Aura
3 - Trail Painter
C - Change color palette (four presets)
Up / Down - Increase or decrease particle size
Left / Right - Decrease or increase particle lifetime
H - Hide or show the control panel
S - Save a screenshot
R - Record a PNG image sequence
V - Export the recorded sequence as an MP4
Esc - Exit the program

## Project Files

- `src/project.py` — Contains the particle system, visual effects, user interface, and exporting functionality.
- `requirements.txt` — Contains the third-party libraries required to run the program.
- `proposal.md` — Contains the original project proposal and development milestones.
- `exports/` — Automatically generated folder containing screenshots, image sequences, and exported videos.

## Design and Implementation

This program builds on the concepts that were introduced throughout the Programming for Digital Arts course, particularly the particle system developed in Chapter 8. Object-oriented programming is used to organize individual particles, manage the particle system, and handle recording functionality. Delta time is used to control particle movement and aging. Alpha transparency creates fading effects.

The exporting functionality builds upon the image sequencing and video generation techniques introduced in Chapter 7. The interface was intentionally kept simple to allow users to focus primarily on creating and experimenting with visual effects.

## Future Improvements

Future improvements could include additional particle effects, adjustable movement speeds, customizable particle shapes, longer recording durations, and more advanced export settings. A more interactive graphical interface could also make the program easier to use and provide greater control over the generated visual effects.