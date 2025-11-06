import math
import tkinter.messagebox
import random
from tkinter import font
from tkinter import *

root = tkinter.Tk()
root.minsize(350,260)
root.title("Time Counter")

time_btn = Button(root, text = "Set Time Countdown", width = 15, bg = "white")