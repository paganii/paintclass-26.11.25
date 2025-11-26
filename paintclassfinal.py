from tkinter import *
from tkinter.colorchooser import askcolor
from tkinter.filedialog import asksaveasfile
from PIL import ImageGrab
import pyautogui
w,h = pyautogui.size()
print(pyautogui.size())

class Paintset(object):
    DEFAULTPENSIZE = 0.5 #This is a constant. Constant is a var that remained unchanged.
    DEFAULTPENCOLOR = "black"
    def __init__(self):
        self.root=Tk()
        self.root.geometry(f"{w}x{h}")
        menubar=Menu(self.root)
        file=Menu(menubar, tearoff=0)
        menubar.add_cascade(label = 'File', menu=file)
        file.add_command(label = 'New File', command=None)
        file.add_command(label = 'Open File', command=None)
        file.add_command(label = 'Save File', command=self.savefunction)
        
        
        edit=Menu(menubar, tearoff=0)
        menubar.add_cascade(label = 'Edit', menu=edit)
        edit.add_command(label = 'Undo', command=None)
        edit.add_command(label = 'Redo', command=None)
        edit.add_command(label = 'Cut', command=None)
        edit.add_command(label = 'Copy', command=None)
        edit.add_command(label = 'Paste', command=None)
        # edit.add_separator() # function?
        edit.add_command(label = 'Exit', command=self.root.destroy)
        self.root.config(menu=menubar)
        
        self.color="white"
        self.penbutton=Button(self.root, text="Pen", command=self.usepen, cursor="hand2", width="15", height="5", background=self.color, foreground="black", border="5", borderwidth="5", relief=SUNKEN)
        self.penbutton.grid(row=0, column=1)
        self.brushbutton=Button(self.root, text="Brush", command=self.usebrush)
        self.brushbutton.grid(row=0, column=3)
        self.eraserbutton=Button(self.root, text="Eraser", command=self.useeraser)
        self.eraserbutton.grid(row=0, column=5)
        self.sizer=Scale(self.root, from_=1, to=100, orient=HORIZONTAL)
        self.sizer.grid(row=0, column=7)
        self.choosecolorbutton=Button(self.root, text="Color", command = self.usecolor)
        
        self.choosecolorbutton.grid( row = 0, column = 9)
        self.resetbutton=Button(self.root, text="Reset", command=self.reset)
                
        self.canvas = Canvas(self.root, bg="lightyellow", width = w, height = h-100, cursor="pencil")
        self.canvas.grid(row=1, columnspan=10)
        self.setup()
        self.root.mainloop()
        
    def setup(self):
        self.oldx=None
        self.oldy=None
        self.linewidth=self.sizer.get()
        self.color=self.DEFAULTPENCOLOR
        self.eraseron=False
        self.activebutton=self.brushbutton
        self.canvas.bind('<B1-Motion>', self.paint)
        self.canvas.bind('<ButtonRelease-1>', self.reset)
        
    def paint(self, event):
        self.linewidth=self.sizer.get()
        paintcolor="white" if self.eraseron else self.color
        if self.oldx and self.oldy:
            self.canvas.create_line(self.oldx, self.oldy, event.x, event.y, width=self.linewidth, fill=paintcolor, capstyle=ROUND, smooth=True, splinesteps=36)
        self.oldx=event.x
        self.oldy=event.y   
    def usepen(self):
        self.activatebutton(self.penbutton) #activatebutton() function is to enable a button
        self.penbutton.config(background=self.color)
    def usebrush(self):
        self.activatebutton(self.brushbutton)
    def usecolor(self):
        self.eraseron=False
        self.color=askcolor(color=self.color) [1]
        # askcolor(...) opens the color picker and returns a tuple— RGB tuple and hex string.
        # [1] takes the second item (the hex string like '#ff0000').
        # The color=... argument sets the initial color shown in the dialog.
    def useeraser(self):
        self.activatebutton(self.eraserbutton, erasermode=True)
    def pensize(self):
        pass
    def activatebutton(self, buttons, erasermode=False):
        self.activebutton.config(relief=RAISED)
        buttons.config(relief=SUNKEN)
        # FLAT, RAISED, SUNKEN, RIDGE, GROOVE, SOLID (or "flat", "raised", "sunken", "ridge", "groove", "solid"
        self.activebutton=buttons
        self.eraseron=erasermode
    def reset(self, event):
        self.oldx, self.oldy = 0, 0
    
    def savefunction(self):
        file=asksaveasfile(defaultextension=".png", filetypes=[("png", "*.png"), ("jpg", "*.jpg")])
        self.canvas.update()
        x=self.canvas.winfo_rootx()
        y=self.canvas.winfo_rooty()
        w=self.canvas.winfo_width()
        h=self.canvas.winfo_height()
        print(file)
        if not file:
            print("Select the file.")
            return
        
        #method 1: with pyautogui
        #image1 = pyautogui.screenshot(region=(x,y, w,h))
        #image1.save(file)
        image2 = ImageGrab.grab(bbox=(x,y,w,h))
        image2.save(file)
        print("Image saved.")


Paintset()