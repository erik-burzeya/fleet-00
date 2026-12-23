# Development Documentation

> ← [Back to fleet-00](../README.md) — The main README introduces the project. This document explores the ideas, decisions and technical processes behind its development.

This is my working documentation for the development of `fleet-00`. It brings together initial ideas, game design concepts, object modeling and technical considerations, documenting how the project evolves from concept to implementation.

## Table of Contents

1. [Development Philosophy](#development-philosophy)
2. [Initial Goals](#initial-goals)
3. [Brainstorming & Game Design](#brainstorming--game-design)
4. [Object & Class Modeling](#object--class-modeling)
5. [Gameplay Mechanics](#gameplay-mechanics)
6. [Visual Design](#visual-design)
7. [Technical Architecture](#technical-architecture)
8. [Development Log](#development-log)

---

## 1. Values (Development Philosophy)

I want this project to reflect my approach to game development, combining respect for the original with my own ideas and standards.

**1. Originality** - *Honour the original* game's design and concept while *exploring new creative directions*.

**2. Simplicity** - Keep mechanics *intuitive* and gameplay *accessible*.

**3. Creativity** – Experiment with new mechanics, enemy behaviours and game design.

**4. Quality** - Maintain  *clean, readable and reliable code* while ensuring *polished mechanics* and a *consistent gameplay experience*.

## 2. Initial Goals

The initial objective is to develop a functional interpretation of the classic Space Invaders gameplay.

The fundamental elements include:

- A controllable spaceship with horizontal movement.
- Laser projectiles.
- Alien formations moving horizontally and descending at the screen boundaries.
- Collision detection and basic game mechanics.

**Initial considerations:**
- Number of invaders: 9 or 18.
- Formation arrangement.
- Player movement and shooting behaviour.
- Basic difficulty progression.

## 3. Brainstorming & Game Design
<!--
A collection of ideas, concepts and possible directions for the game.
--->
### Potential Features
<!--
1. **Diverse Enemy Behaviour** – Distinct movement patterns, abilities and attack strategies.
2. **Dynamic Enemy Formations** – Changing formations, splitting groups and coordinated attacks.
3. **Adaptive Difficulty** – Progressively adjust enemy speed, aggression and attack frequency.
4. **Multiple Weapon Systems** – Different weapons with unique firing patterns and damage characteristics.
5. **Player Progression** – Spacecraft upgrades, defensive improvements and unlockable abilities.
6. **Boss Encounters** – Powerful enemies with distinct attack patterns and combat phases.
7. **Dynamic Environments** – Different space environments with unique visual characteristics and gameplay hazards.

*These are initial concepts rather than fixed implementation requirements.*
--->
### Additional Ideas
<!--
_Add further brainstorming notes, alternative mechanics and concepts here._
--->
## 4. Object & Class Modeling
<!--
This section covers the conceptual design of the game's objects, their attributes, methods, behaviours and relationships.
--->
### Initial Game Objects
<!--
The initial visual concepts consist of three fundamental objects:

- **Starship (Styrri)** – The player-controlled spaceship.
- **Invader (Pixie)** – The alien enemies.
- **Laser** – Projectiles fired by the player.
--->
### Class Modeling
<!--
For each object, document the following:

- Purpose and responsibilities.
- Attributes and properties.
- Methods and behaviours.
- Interactions with other objects.
- Relationships to other classes.

_Add UML diagrams, class definitions and modeling notes here._
--->
## 5. Gameplay Mechanics
<!--
Documentation of individual gameplay systems and their interactions.

Potential topics:

- Player movement and controls.
- Projectile behaviour and shooting.
- Enemy movement and formation logic.
- Collision detection.
- Damage and destruction.
- Lives and scoring.
- Waves and difficulty progression.

_Describe the underlying logic, relevant algorithms and implementation considerations._
--->
## 6. Visual Design
<!--
Documentation of the game's visual identity and graphical elements.
--->
### Art Direction
<!--
The visual direction is inspired by the original pixel-based aesthetic of Space Invaders, while allowing room for individual designs and animations.
--->
### Game Assets
<!--
| Object | Asset |
|---|---|
| Invader | `invaders-purple-01.gif` |
| Starship | `starship-v1-01.gif` |
here._
--->
### Display & Resolution
<!--
The original Space Invaders used a resolution of approximately 224 × 240 pixels.

To preserve its original proportions while improving visual clarity, this project uses 2× integer scaling, resulting in a resolution of **448 × 480 pixels**.

_Add screenshots, sprite explorations and further visual references here._
--->
## 7. Technical Architecture
<!--
Documentation of the underlying software structure and technical implementation.
--->
### Current Technical Foundation
<!--
- **Language:** Python
- **GUI Framework:** Tkinter
- **Rendering:** Tkinter Canvas
- **Main Game Loop:** `root.after()`
- **Canvas Resolution:** 448 × 480 pixels
--->
### Architecture & Design Decisions
<!--
Potential topics:

- Game loop and update logic.
- Rendering and sprite management.
- Input handling.
- Game object management.
- Collision detection.
- Game states and transitions.
- Class relationships and dependencies.

_Document architectural decisions, alternative approaches and relevant implementation details._
--->
## 8. Development Log
<!--
A chronological record of significant development milestones, technical decisions and changes.

| Date | Milestone | Description |
|---|---|---|
| YYYY-MM-DD | Project Setup | Initial project structure. |
| | | |
| | | |

Focus on meaningful progress and decisions rather than documenting every individual code change.

---

--->