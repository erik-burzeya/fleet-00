# Python Arcade  Game

# Tkinter ist eine in Python integrierte Schnittstelle zu einem grafischen Toolkit namens Tk. 
# Damit kann Python grafische Anwendungen statt nur Text in der Konsole erzeugen. 
# Python 3.14.7 documentation: https://docs.python.org/3/library/tkinter.html?utm_source=chatgpt.com 

# ---- ---- ---- ---- #


'''Tkinter
    # "import tkinter as tk" ist spezifischer, weil direkt die Klasse tk abgerufen wird, 
    # bedeutet aber mehr Schreibarbeit. Dies ist in größeren Projekten nützlich.
''' 
from tkinter import *
from tkinter import ttk

# WINDOW
root = Tk() # root ist der Variablenname für das Fenster Tk()
root.title("Space Invaders")
root.geometry("448x480")


# ---- ---- ---- ---- #


# CANVAS
canvas = Canvas(root, width=448, height=480, bg="black")
canvas.pack() # Sichtbarmachung der Zeichenfläche

# ---- ---- ---- ---- #

from tkinter import TclError


# ---- ---- ---- ---- #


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


# BEWEGUNG DES RAUMSCHIFFES
def move_left(event):
    canvas.move(spaceship, -5,0)

def move_right(event):
    canvas.move(spaceship, 5,0)

canvas.bind("<a>", move_left)
canvas.bind("<d>", move_right)

canvas.focus_set()


# ---- ---- ---- ---- #


mainloop()


# ---- ---- ---- ---- #


# Kommentare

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