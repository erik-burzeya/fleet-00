# Python Arcade  Game

# Tkinter ist eine in Python integrierte Schnittstelle zu einem grafischen Toolkit namens Tk. 
# Damit kann Python grafische Anwendungen statt nur Text in der Konsole erzeugen. 
# Python 3.14.7 documentation: https://docs.python.org/3/library/tkinter.html?utm_source=chatgpt.com 

# region IMPORT

'''Tkinter
    # "import tkinter as tk" ist spezifischer, weil direkt die Klasse tk abgerufen wird, 
    # bedeutet aber mehr Schreibarbeit. Dies ist in größeren Projekten nützlich.
''' 
from tkinter import *
from tkinter import ttk
from tkinter import TclError

# endregion

# region WINDOW

root = Tk() # root ist der Variablenname für das Fenster Tk()
root.title("Space Invaders")
root.geometry("448x480")

root.configure(bg="black") # Beim Umschalten zwischen fenstern blitzt so nichts weiß auf.

# endregion

# region CONTAINER

# region LADEN
menu_frame = Frame(root, bg="#f6f6fe")
game_frame = Frame(root, bg="black")
# endregion

# region WECHSELN
def zeige_game():
    menu_frame.pack_forget()                    # Ausblenden
    game_frame.pack(fill="both", expand=True)   # Anzeigen

def zeige_menu():
    game_frame.pack_forget()                    # Ausblenden
    menu_frame.pack(fill="both", expand=True)   # Anzeigen
# endregion

# region DESIGN FESTLEGEN
Hintergrund = "#f6f6fe"
Titel = "#262626"

Blau_Hell = "#cbe5ff"
Blau_Sekundär = "#6fb2ff"
Grau = "#e1e1e1"

# endregion

# region MENÜ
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
# endregion

# region GAME
canvas = Canvas(game_frame, width=448, height=480, bg="black")
canvas.pack()
# Button(game_frame, text="MENU", command=zeige_menu).place(x=10, y=10)
# endregion GAME

# endregion CONTAINER

# region CANVAS

# canvas = Canvas(root, width=448, height=480, bg="black")
# canvas.pack() # Sichtbarmachung der Zeichenfläche

# endregion

# region ANIMATION

# Spaceship Frames
# GIF laden und alle Frames verkleinert speichern
spaceship_frames = []
i = 0
while True:
    try:
        frame = PhotoImage(file="assets/starship-v1-01.gif", format=f"gif -index {i}")
        spaceship_frames.append(frame.subsample(6, 6))
        i += 1
    except TclError:
        break
spaceship = canvas.create_image(224, 410, image=spaceship_frames[0]) 

# Animation Spaceship
# GIF animieren
current_frame_s = 0
def animate_s():
    global current_frame_s
    current_frame_s = (current_frame_s + 1) % len(spaceship_frames)
    canvas.itemconfig(spaceship, image=spaceship_frames[current_frame_s])
    root.after(100, animate_s)
animate_s()

# ---- ---- ---- ---- #

# Invador Frames
# GIF laden und alle Frames verkleinert speichern
invador_frames = []

i = 0

while True:
    try:
        frame = PhotoImage(file="assets/invaders-purple-01.gif", format=f"gif -index {i}")
        invador_frames.append(frame.subsample(8, 8))
        i += 1
    except TclError as e:
        print(e)
        break

invador = canvas.create_image(224, 110, image=invador_frames[0]) 

# Animation Invador
# GIF animieren
current_frame_a = 0
def animate_i():
    global current_frame_a
    current_frame_a = (current_frame_a + 1) % len(invador_frames)
    canvas.itemconfig(invador, image=invador_frames[current_frame_a])
    root.after(100, animate_i)
animate_i()

invaders = []

# ---- ---- ---- ---- #

# Laser Frames (pink)
laser_frames = []
i = 0

while True:
    try:
        frame = PhotoImage(file="assets/laser-pink-01.gif", format=f"gif -index {i}")
        laser_frames.append(frame.subsample(26, 26))
        i += 1
    except TclError:
        break

# Animation Laser
# GIF animieren
current_frame_l = 0

# laser = canvas.create_image(224, 410, image=laser_frames[0])

def animate_l():
    global current_frame_l
    current_frame_l = (current_frame_l + 1) % len(laser_frames)
    # canvas.itemconfig(laser, image=laser_frames[current_frame_l])
    root.after(100, animate_l)

animate_l()

# endregion

# region ARTILLERIE

laser_shots = []
keys_pressed = set()

def key_press(event):
    keys_pressed.add(event.keysym.lower()) # Fügt ein Element der Menge keys_pressed hinzu

def key_release(event):
    keys_pressed.discard(event.keysym.lower()) # Entfernt ein Element aus der Menge keys_pressed = set()

root.bind("<KeyPress>", key_press) # Erkennt eine "Ereignisbindung"
root.bind("<KeyRelease>", key_release) # Erkennt eine "Ereignisbindung", aber für das Loslassen einer Taste

canvas.focus_set()
# endregion

# region BEWEGUNG

    # region BEWEGUNG DES RAUMSCHIFFES
def movement():
    if "a" in keys_pressed:     # Prüft das Vorhandensein von "a" in der Mengekeys_pressed
        canvas.move(spaceship, -5, 0)

    if "d" in keys_pressed:     # Prüft das Vorhandensein von "d" in der Mengekeys_pressed
        canvas.move(spaceship, 5, 0)

    if "w" in keys_pressed:     # ...
        canvas.move(spaceship, 0, -5)

    if "s" in keys_pressed:     # ...
        canvas.move(spaceship, 0, 5)
    
    root.after(44, movement)

    for i in laser_shots:
            canvas.move(i, 0, -5)
# endregion

    # region BEWEGUNG DER LASER
current_frame_l = 0

def laser_press(event):
    if event.keysym.lower() == "space":
        x, y = canvas.coords(spaceship)
        laser_shots.append(
        canvas.create_image(x, y - 4, image=laser_frames[0])
        )

root.bind("<KeyPress>", laser_press, add="+")

root.after(44, movement)
# endregion

# endregion

# region MAINLOOP()

zeige_menu()
mainloop()

# endregion

# region Kommentare

# ---- ---- ---- ---- # # ---- ---- ---- ---- # # ---- ---- ---- ---- #
 
'''
invader_img = PhotoImage(file="assets/invaders-purple-01.gif")
invader_img = invader_img.subsample(6, 6)
'''

''' Dokumentation -- Hinweise

move(tagOrId, xAmount, yAmount, /)
Move each of the items given by tagOrId in the canvas coordinate space by adding xAmount to every x-coordinate and yAmount to every y-coordinate of the item.

moveto(tagOrId, x='', y='')
Move the items given by tagOrId so that the first coordinate pair (the upper-left corner of the bounding box) of the lowest matching item is at position (x, y). x or y may be an empty string, in which case the corresponding coordinate is unchanged. All matching items keep their positions relative to each other.

Added in version 3.8.

scale(tagOrId, xOrigin, yOrigin, xScale, yScale, /)
Rescale the coordinates of all items given by tagOrId in canvas coordinate space. Each x-coordinate is adjusted so that its distance from xOrigin changes by a factor of xScale, and each y-coordinate so that its distance from yOrigin changes by a factor of yScale (a factor of 1.0 leaves the coordinate unchanged).

delete(*tagOrIds)
Delete each of the items given by the tagOrIds arguments.

'''

# Interessante Farben: 
# - #fcfaf2
# -

''' Stats (optional)
def update_stats():
    print(f"{root.winfo_width()}x{root.winfo_height()}")
    root.after(1000, update_stats)
update_stats()
root.after(1000, update_stats)
'''

# ---- ---- ---- ---- # # ---- ---- ---- ---- # # ---- ---- ---- ---- #


# endregion