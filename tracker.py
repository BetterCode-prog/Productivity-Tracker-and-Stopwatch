import tkinter as tk
from datetime import date
import pygetwindow as gw
import json
import os
from pynput import keyboard,mouse # type: ignore

class Tracker:
   def __init__(self,window):
    self.coding_active = False
    self.game_active = False
    self.timer = 0
    self.timer_game = 0
    self.today = str(date.today())
    self.afk_code = 0
    self.afk_game = 0
    self.alive = True

    def activity(*args):
     self.afk_code = 0
     self.afk_game = 0
 
    keyboard.Listener(on_press=activity).start()
    mouse.Listener(on_move=activity).start()

    self.window = window
    self.root = window.winfo_toplevel()
    self.canvas = tk.Canvas(self.window, bg="#2F2F9E", highlightthickness=0)
    self.scrollbar = tk.Scrollbar(self.window, orient="vertical")
    self.scrollbar.config(command=self.canvas.yview)
    self.canvas.configure(yscrollcommand=self.scrollbar.set)
    self.frame = tk.Frame(self.canvas, bg="#2F2F9E")
    self.canvas.create_window((0, 0), window=self.frame, anchor="nw")
    self.root.resizable(False, False)
    self.root.title("tracker")
    self.window.configure(bg="#03001F")

    self.code_label = tk.Label(
    self.window,
    text="Coding time",
    font=("Arial", 40, "bold"),
    bg="#698820",
    fg="#041f40"
    )

    self.game_label = tk.Label(
    self.window,
    text="Gaming time",
    font=("Arial", 40, "bold"),
    bg="#AF97D2",
    fg="#041f40"
    )

    self.code_time = tk.Label(
    self.window,
    text="00:00:00",
    font=("Arial", 40, "bold"),
    bg="#698820",
    fg="#041f40"
    )

    self.game_time = tk.Label(
    self.window,
    text="00:00:00",
    font=("Arial", 40, "bold"),
    bg="#AF97D2",
    fg="#041f40"
    )
    
    self.history_button_game = tk.Button(self.window, text="History",width=15,height=2,fg="white",bg="#efad44",command=self.history_game)
    self.history_button = tk.Button(self.window, text="History",width=15,height=2,fg="white",bg="#efad44",command=self.history)

    self.coding_track_button = tk.Button(self.window, text="</> Time",width=20,height=2,fg="white",bg="#cd5f5f",command=self.coding_time)
    self.coding_track_button.place(x=100, y=100)

    self.coding_time_back_button = tk.Button(self.window, text="⬅️",width=4,height=1,fg="white",bg="#a94d4d",command=self.show_activity_menu)
    self.gaming_time_back_button = tk.Button(self.window, text="⬅️",width=4,height=1,fg="white",bg="#a94d4d",command=self.show_activity_menu)

    self.history_code_back = tk.Button(self.window, text="⬅️",width=4,height=1,fg="white",bg="#a94d4d",command=self.coding_time)
    self.history_game_back = tk.Button(self.window, text="⬅️",width=4,height=1,fg="white",bg="#a94d4d",command=self.gaming_time)

    self.game_track_button = tk.Button(self.window, text="🎮 Time",width=20,height=2,fg="white",bg="#4c19b3",command=self.gaming_time)
    self.game_track_button.place(x=100, y=200)
    self.load_data()
    self.window.after(1000,self.check_activity)
   
   def coding_time(self):
      if not self.alive:
           return 
      self.coding_track_button.place_forget()
      self.back_button.place_forget()
      self.game_track_button.place_forget()
      self.window.configure(bg="#698820")
      self.history_button.place(x=200,y=20)
      self.coding_time_back_button.place(x=20, y=20)
      self.code_label.place(x=50,y=70)
      self.code_time.place(x=60,y=150)
      self.history_code_back.place_forget()
      self.canvas.place_forget()
      self.history_game_back.place_forget()
      self.scrollbar.place_forget()

   def gaming_time(self):
      if not self.alive:
           return 
      self.canvas.place_forget()
      self.scrollbar.place_forget()
      self.coding_track_button.place_forget()
      self.game_track_button.place_forget()
      self.history_code_back.place_forget()
      self.back_button.place_forget()
      self.window.configure(bg="#AF97D2")
      self.game_label.place(x=50,y=70)
      self.game_time.place(x=60,y=150)
      self.gaming_time_back_button.place(x=20, y=20)
      self.history_button_game.place(x=200,y=20)
      self.history_game_back.place_forget()

   def show_activity_menu(self):
      if not self.alive:
           return
      self.back_button.place(x=20,y=20)
      self.coding_track_button.place(x=100, y=100)
      self.game_track_button.place(x=100, y=200)
      self.code_label.place_forget()
      self.code_time.place_forget()
      self.game_label.place_forget()
      self.game_time.place_forget()
      self.history_button.place_forget()
      self.history_button_game.place_forget()
      self.coding_time_back_button.place_forget()
      self.gaming_time_back_button.place_forget()
      self.history_code_back.place_forget()
      self.history_game_back.place_forget()
      self.canvas.place_forget()
      self.scrollbar.place_forget()
      self.window.configure(bg="#03001F")

   def history(self):
      if not self.alive:
           return 
      self.canvas.configure(bg="#2F2F9E")
      self.frame.configure(bg="#2F2F9E")
      self.history_button.place_forget()
      self.code_label.place_forget()
      self.code_time.place_forget()
      self.game_label.place_forget()
      self.game_time.place_forget()
      self.back_button.place_forget()
      self.coding_time_back_button.place_forget()
      self.gaming_time_back_button.place_forget()
      self.window.configure(bg="#2F2F9E")
      self.canvas.place(x=0, y=0, width=380, height=300)
      self.scrollbar.place(x=380, y=0, height=300)
      self.history_code_back.place(x=20,y=20)
      for child in self.frame.winfo_children():
       child.destroy()
      tk.Label(self.frame, text="", bg="#2F2F9E").pack(pady=20)
      for i in self.data:
       text = f"{i}  {self.time_conversion(self.data[i]['coding_time'])}"
       code_label = tk.Label(
           self.frame,
           text=text,
            font=("Arial", 17, "bold"),
           bg="#2F2F9E",
           fg="#ffffff"
              )
       code_label.pack(anchor="w",padx=10, pady=5)
      self.frame.update_idletasks()
      self.canvas.configure(scrollregion=self.canvas.bbox("all"))
      self.canvas.place(x=0, y=0, width=380, height=300)
      self.scrollbar.place(x=380, y=0, height=300)
   
   def history_game(self):
      if not self.alive:
           return 
      self.canvas.configure(bg="#22650E")
      self.frame.configure(bg="#22650E")
      self.history_button_game.place_forget()
      self.code_label.place_forget()
      self.code_time.place_forget()
      self.game_label.place_forget()
      self.game_time.place_forget()
      self.back_button.place_forget()
      self.coding_time_back_button.place_forget()
      self.gaming_time_back_button.place_forget()
      self.window.configure(bg="#22650E")
      self.canvas.place(x=0, y=0, width=380, height=300)
      self.scrollbar.place(x=380, y=0, height=300)
      self.history_game_back.place(x=20,y=20)
      for child in self.frame.winfo_children():
       child.destroy()
      tk.Label(self.frame, text="", bg="#22650E").pack(pady=20)
      for i in self.data:
       text = f"{i}  {self.time_conversion(self.data[i]['gaming_time'])}"
       code_label = tk.Label(
           self.frame,
           text=text,
            font=("Arial", 17, "bold"),
           bg="#22650E",
           fg="#ffffff"
              )
       code_label.pack(anchor="w",padx=10, pady=5)
      self.frame.update_idletasks()
      self.canvas.configure(scrollregion=self.canvas.bbox("all"))
      self.canvas.place(x=0, y=0, width=380, height=300)
      self.scrollbar.place(x=380, y=0, height=300)
   def destroy(self):

      self.coding_track_button.place_forget()
      self.game_track_button.place_forget()
      self.code_label.place_forget()
      self.game_label.place_forget()
      self.code_time.place_forget()
      self.game_time.place_forget()
      self.history_button.place_forget()
      self.history_button_game.place_forget()
      self.canvas.place_forget()
      self.scrollbar.place_forget()
      self.alive = False

   def load_data(self):
    if not self.alive:
           return 
    self.data = {self.today : {
        "coding_time": self.timer,
        "gaming_time": self.timer_game
          }
               }
    
    if os.path.exists("data.json"):
        with open("data.json", "r") as file:
            self.data = json.load(file)
         
        if self.today not in self.data:
          self.data[self.today] = {
          "coding_time": self.timer,
          "gaming_time": self.timer_game
            }
          self.save_data()
          
        self.timer = self.data[self.today]["coding_time"]
        self.timer_game = self.data[self.today]["gaming_time"]
        

   def save_data(self):
    if not self.alive:
           return 
          
    self.data[self.today]["coding_time"] = self.timer
    self.data[self.today]["gaming_time"] = self.timer_game

    with open("data.json", "w") as file:
        json.dump(self.data, file)

   def time_conversion(self,final_secs):
         if not self.alive:
           return 
         hours = final_secs // 3600
         secs_left = final_secs % 3600
         minutes = secs_left // 60   
         secs = secs_left % 60

         return(f"{hours:02}:{minutes:02}:{secs:02}")

   def check_activity(self):
      if not self.alive:
       return
      self.window.after(1000,self.check_activity)
      self.afk_game += 1
      self.afk_code += 1
      self.coding_active = False
      self.game_active = False
      window = gw.getActiveWindow()

      if not window:
         return

      if "Visual Studio Code" in window.title or window.title == "Learning Through Problem Solving - Brave":
        self.coding_active = True
      
      if "TLauncher" in window.title:
        self.game_active = True
      
      if self.coding_active and self.afk_code < 180:
         self.timer += 1
         self.code_time.config(text=self.time_conversion(self.timer))
         self.save_data()
         
      if self.game_active and self.afk_game < 180: 
         self.timer_game += 1
         self.game_time.config(text=self.time_conversion(self.timer_game))
         self.save_data()
