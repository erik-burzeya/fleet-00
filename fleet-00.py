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

canvas = Canvas(root, width=224, height=240)
canvas.pack() # Sichtbarmachung der Zeichenfläche

# OBJEKT - GIF-Verknüpfung

spaceship_img = PhotoImage(file="assets/starship-v1-01.gif") # Laden des Gif
spaceship = canvas.create_image(112, 210, image=spaceship_img) # Erstellen eines Bildobjektes

mainloop()






 





















'''
def update_stats():
    print(f"{root.winfo_width()}x{root.winfo_height()}")
    root.after(1000, update_stats)
update_stats()
root.after(1000, update_stats)
'''