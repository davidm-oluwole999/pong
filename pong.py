from tkinter import *
import time
import random
from tkinter import messagebox
import pyautogui

root= Tk()
root.title('Ping Pong')
width, height= pyautogui.size()
root.geometry(f'{width}x{height}')
root.configure(bg= 'black')
root.resizable(0,0)



canvas= Canvas(root, width= width, height= height, bg='forestgreen', highlightbackground= 'navajowhite', highlightcolor= 'limegreen', highlightthickness= 5)
canvas.pack() 

canvas.create_line(width//2, 0, width//2, height, fill= 'mediumseagreen', width= 10, capstyle= 'round')

x0= width- 50
y0= height- 50
x1= width+ 50
y1= height+ 50

canvas.create_oval(x0, y0, x1, y1, outline= 'mediumseagreen')

class Paddle:
    def __init__(self, c, x, y):
        self.c= c
        self.x= x
        self.y= y
        self.paddle= canvas.create_rectangle(x, y, x+ 20, y+ 100, fill= c)
        self.delta= 0
    
    def move_paddle(self, keyup, keydown):
        canvas.bind_all(keyup, self.moveup)
        canvas.bind_all(keydown, self.movedown)
    
    def draw(self):
        canvas.move(self.paddle, 0, self.delta)
        pos= canvas.coords(self.paddle)
        if pos[1]<= 0 or pos[3]>= height:
            self.delta= 0
    
    def moveup(self, event):
        self.delta= -4
    
    def movedown(self, event):
        self.delta= 4

lpad= Paddle('red', 20, height//2)
lpad.move_paddle('w', 's' )
        
rpad= Paddle('gold', width- 40, height//2)
rpad.move_paddle('<KeyPress-Up>', '<KeyPress-Down>' )

while True:
    lpad.draw()
    rpad.draw()
    root.update_idletasks()
    root.update()
    break


root.mainloop()