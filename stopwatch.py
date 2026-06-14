import time
import tkinter as tk
import time

class Stopwatch:
  def __init__(self,window):
   self.timer = 0
   self.start_timer_flag = False
   self.stop_timer_flag = False
   self.reset_timer_flag = False
   self.hours = 0
   self.secs = 0
   self.secs_left = 0
   self.minetes = 0
   self.time_paused = 0
   self.new_time = 0
   self.alive = True
   

   self.window = window
   self.root = window.winfo_toplevel()
   self.root.resizable(False, False)
   self.root.title("Chalrenoob")
   self.window.configure(bg="#050034")
  

   self.label = tk.Label(
    self.window,
    text="00:00:00",
    font=("Arial", 40, "bold"),
    bg="#050034",
    fg="#60a5fa"
    )
   self.label.place(x=100,y=100)

   self.start_button = tk.Button(self.window, text="Start",width=10,height=1,bg="#10b981",
    fg="white",command=self.start_timer)
   self.start_button.place(x=75, y=210)


   self.stop_button = tk.Button(self.window, text="Stop",width=10,height=1,fg="white",bg="#ef4444",command=self.stop_timer)
   self.stop_button.place(x=245, y=209.5)

   self.reset_button = tk.Button(self.window, text="↺",width=10,height=1,fg="white",bg="#5c2582",command=self.reset_timer)
   self.reset_button.place(x=160, y=210)

   self.window.after(50,self.update_timer)

  def start_timer(self):
   self.start_timer_flag = True
   self.start_time = int(time.time())

  def stop_timer(self):
   self.stop_timer_flag = True

  def reset_timer(self):
   self.reset_timer_flag = True

  def destroy(self):
   self.start_button.place_forget()
   self.reset_button.place_forget()
   self.stop_button.place_forget()
   self.label.place_forget()
   self.alive = False
   

  def update_timer(self):
   
   if not self.alive:
    return
   self.window.after(50,self.update_timer)
   if self.reset_timer_flag:
    self.start_timer_flag = False
    self.hours = 0
    self.secs = 0
    self.secs_left = 0
    self.minetes = 0
    self.timer = 0
    self.time_paused = 0
    self.new_time = 0
    self.final_time = (f"{self.hours:02}:{self.minetes:02}:{self.secs:02}")
    self.label.config(text=self.final_time)
    self.reset_timer_flag = False
   if self.stop_timer_flag:
    self.stop_timer_flag = False
    self.start_timer_flag = False
    self.time_paused = self.timer

    return
   if self.start_timer_flag:
    self.current_time = int(time.time())
    self.timer = self.current_time - self.start_time
    self.new_time = self.timer + self.time_paused
    self.timer = self.new_time
    self.hours = self.new_time // 3600
    self.secs_left = self.new_time % 3600
    self.minetes = self.secs_left // 60   
    self.secs = self.secs_left % 60

   self.final_time = (f"{self.hours:02}:{self.minetes:02}:{self.secs:02}")
   self.label.config(text=self.final_time)
  


   # hours = 0
   # secs = 0
   # secs_left = 0
   # minetes = 0
   # timer = 0
   # final_time = (f"{hours:02}:{minetes:02}:{secs:02}")
   # label.config(text=final_time)
