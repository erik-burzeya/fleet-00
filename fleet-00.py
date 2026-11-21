# Python Arcade  Game

# Tkinter ist eine in Python integrierte Schnittstelle zu einem grafischen Toolkit namens Tk. 
# Damit kann Python grafische Anwendungen statt nur Text in der Konsole erzeugen. 
# Python 3.14.7 documentation: https://docs.python.org/3/library/tkinter.html?utm_source=chatgpt.com 

# ---- ---- ---- ---- #


# Tkinter
    # "import tkinter as tk" ist spezifischer, weil direkt die Klasse tk abgerufen wird, 
    # bedeutet aber mehr Schreibarbeit. Dies ist in größeren Projekten nützlich.
from tkinter import *
from tkinter import ttk

# WINDOW
root = Tk() # root ist der Variablenname für das Fenster Tk()
root.title("Space Invaders")
root.geometry("448x480")

# CANVAS

canvas = Canvas(root, width=448, height=480, bg="black")
canvas.pack() # Sichtbarmachung der Zeichenfläche

# DIF-VERKLEINERN

from tkinter import TclError

# GIF laden und alle Frames verkleinert speichern
frames = []
i = 0

while True:
    try:
        frame = PhotoImage(file="assets/starship-v1-01.gif", format=f"gif -index {i}")
        frames.append(frame.subsample(6, 6))
        i += 1
    except TclError:
        break

# Erstes Frame auf dem Canvas platzieren
spaceship = canvas.create_image(224, 410, image=frames[0])

# Animation
current_frame = 0

def animate():
    global current_frame
    current_frame = (current_frame + 1) % len(frames)
    canvas.itemconfig(spaceship, image=frames[current_frame])
    root.after(100, animate)
animate()

# OBJEKT - GIF-Verknüpfung

spaceship_img = PhotoImage(file="assets/starship-v1-01.gif") # Laden des Gif
spaceship_img = spaceship_img.subsample(6, 6)  # halbiert das Bild



mainloop()




# Interessante Farben: 
# - #fcfaf2
# -


 





















'''
def update_stats():
    print(f"{root.winfo_width()}x{root.winfo_height()}")
    root.after(1000, update_stats)
update_stats()
root.after(1000, update_stats)
'''