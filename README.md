<br>

<p align="center">
  <img src="assets/circle_1.png" width="46" alt="Invader">
</p>

<h1 align="center">
  fleet-00
</h1>

<p align="center">
  A personal reinterpretation of <i>Space Invaders</i> (1978), built with Python.
</p>

<p align="center">
  <a href="./documentation/DEVELOPMENT.md">Development Documentation →</a>
</p>

<br>

> Curious about how the game is designed and developed? Explore the [development documentation](documentation/DEVELOPMENT.md) for brainstorming, class modeling, technical concepts and development notes.
<br>

## About

`fleet-00` is my first ever arcade game with python. It is my version of the game **Space Invaders** by **Tomohiro Nishikado** from *1978*. It is a learning project. The project combines my interest in programming and game design

## Planned Gameplay

The initial goal is to create a functional arcade shooter featuring:

The first goal is a working game with **invaders** (18 or 9), **lasers** and (of course) our **spaceship**. The invaders will move from border to border and also down with every contact. The spaceship can be moved horizontally. The spaceship should be able to shoot lasers.

### Technical Stack
The game is written in **Python** and  uses Tkinter for the GUI.

## Getting Started

**Requirements:** Python 3

Run the game from the project directory:

```bash
python fleet-00.py
```

## Game Characters

The current three objects "starship", "invador" and "laser" recieve individual designs (.giv) in a simple pixel style. 

*These are the participants of our game:*

<table align="center" style="border: none;">
  <tr>
    <td align="center" style="border: none;">
      <img src="assets/invaders-purple-01.gif" width="64" alt="Pixie">
    </td>
    <td align="center" style="border: none;">
      <img src="assets/starship-v1-01.gif" width="100" alt="Styrri">
    </td>
  </tr>
  <tr>
    <td align="center" style="border: none;">
      <sub>Pixie — Invader</sub>
    </td>
    <td align="center" style="border: none;">
      <sub>Styrri — Ship</sub>
    </td>
  </tr>
</table>

*More participants are expected shortly.*

## Inspiration

Inspired by *Space Invaders*, developed by **Tomohiro Nishikado** and released by Taito in **1978**.



<!--
---
---
---
---
---
---
---
---
---
---

### Window

<img src="documentation/Window_And_Starship.png" width="210" alt="doc-1" align="left" style="padding-right: 20px">

Originally, **Space Invaders** used a `224 x 240 px` resolution. To retain its original proportions while improving visual clarity and playability, my version uses a 2x integer scaling, resulting in a `448 x 480 px` canvas.

<br clear="left">

<br>



```
Label(
    menu_frame, 
    text="SPACE INVADERS", 
    fg=Titel, 
    font=("Consolas", 24, "bold"), 
    bg=Hintergrund
    ).pack(pady=85)
Button(
    menu_frame, 
    text="START GAME", 
    command=zeige_game
    ).pack(pady=110)
```
--->

<!--
### Play the game

1. Download the repository
2. Install Python 3 if not already installed
3. Run `flee.py`
--->

## Copyright & Usage

Copyright © 2026 Erik J. Burzeya. All rights reserved.

This repository is publicly available for viewing and educational reference.

No license is granted for copying, modifying, distributing, or commercially using this project's source code or assets outside the permissions provided by GitHub's Terms of Service.

All rights remain with the respective copyright holders.

