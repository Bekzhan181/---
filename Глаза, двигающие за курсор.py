
import tkinter as tk
import math

root = tk.Tk()
root.title("Eyes Tracker")
root.geometry("800x500")
root.configure(bg="#171923")

canvas = tk.Canvas(
    root,
    width=800,
    height=500,
    bg="#171923",
    highlightthickness=0
)
canvas.pack()

# Положение глаз
eye_positions = [(320, 240), (480, 240)]
eye_radius_x = 85
eye_radius_y = 105

pupils = []
eye_parts = []

for x, y in eye_positions:
    # Белок глаза
    eye = canvas.create_oval(
        x-eye_radius_x, y-eye_radius_y,
        x+eye_radius_x, y+eye_radius_y,
        fill="white", outline=""
    )

    # Зрачок
    pupil = canvas.create_oval(
        x-25, y-25, x+25, y+25,
        fill="#171923", outline=""
    )

    eye_parts.append(eye)
    pupils.append(pupil)

def follow_mouse(event):
    for i, (x, y) in enumerate(eye_positions):
        dx = event.x - x
        dy = event.y - y

        distance = math.sqrt(dx**2 + dy**2)

        if distance > 35:
            dx = dx / distance * 35
            dy = dy / distance * 35

        canvas.coords(
            pupils[i],
            x+dx-25, y+dy-25,
            x+dx+25, y+dy+25
        )

def blink(event):
    for eye in eye_parts:
        coords = canvas.coords(eye)
        x1, y1, x2, y2 = coords

        center_y = (y1+y2)/2

        canvas.coords(
            eye,
            x1, center_y-5,
            x2, center_y+5
        )

        canvas.itemconfig(pupils[eye_parts.index(eye)], state="hidden")

    root.after(180, open_eyes)

def open_eyes():
    for i, eye in enumerate(eye_parts):
        x, y = eye_positions[i]

        canvas.coords(
            eye,
            x-eye_radius_x, y-eye_radius_y,
            x+eye_radius_x, y+eye_radius_y
        )

        canvas.itemconfig(pupils[i], state="normal")

canvas.bind("<Motion>", follow_mouse)
root.bind("<Button-1>", blink)

root.mainloop()
