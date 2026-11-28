<h1>
  <img src="assets/circle_1.png" width="40" alt="Invader" style="vertical-align: -10px;">
  fleet-00
</h1>

> `fleet-00` is my first ever arcade game with python. It is my version of the game "**Space Invaders**" by **Tomohiro Nishikado** from *1978*. It is a learning project. Below, I will document the development and learning process. 

<!--*Click here to [play](#play-the-game) the game.*--->



## Documentation

### Setup
The project contains a python file and README document.

The first goal is a working game with **invaders** (18 or 9), **lasers** and (of course) our **spaceship**. The invaders will move from border to border and also down with every contact. The spaceship can be moved horizontally. The spaceship should be able to shoot lasers.

### Objects

The three objects "starship", "invador" and "laser" recieve individual designs (.giv) in a simple pixel style. 

*These are the participants of our game:*

<img src="assets/invaders-purple-01.gif" width="40" alt="Invader" style="vertical-align: -10px;"> (Pixie)

<img src="assets/starship-v1-01.gif" width="40" alt="Invader" style="vertical-align: -10px;"> (Styrri)

<br>

*More participants are expected shortly.*

### Window

<img src="documentation/Window_And_Starship.png" width="210" alt="doc-1" align="left" style="padding-right: 20px">

Originally, **Space Invaders** used a `224 x 240 px` resolution. To retain its original proportions while improving visual clarity and playability, my version uses a 2x integer scaling, resulting in a `448 x 480 px` canvas.

<br clear="left">

<br>

<!--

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
