import tkinter as tk
from stopwatch import Stopwatch
from tracker import Tracker

MENU_BG = "#232323"
STOPWATCH_BG = "#050034"
TRACKER_BG = "#03001F"
BUTTON_BG = "#ef4444"

window = tk.Tk()
window.withdraw()
window.resizable(False, False)
window.title("Productivity App")
window.geometry("400x300")
window.configure(bg=MENU_BG)


def make_button(parent, text, command, width=20, height=2):
   return tk.Button(
      parent,
      text=text,
      width=width,
      height=height,
      fg="white",
      bg=BUTTON_BG,
      activeforeground="white",
      activebackground=BUTTON_BG,
      command=command,
   )


def show_menu():
   window.title("Productivity App")
   menu_frame.tkraise()


def show_stopwatch():
   window.title("Chalrenoob")
   stopwatch_frame.tkraise()
   stopwatch_back_button.lift()


def show_tracker():
   window.title("tracker")
   tracker_app.show_activity_menu()
   tracker_frame.tkraise()
   tracker_back_button.lift()


menu_frame = tk.Frame(window, bg=MENU_BG)
stopwatch_frame = tk.Frame(window, bg=STOPWATCH_BG)
tracker_frame = tk.Frame(window, bg=TRACKER_BG)

for frame in (menu_frame, stopwatch_frame, tracker_frame):
   frame.place(x=0, y=0, width=400, height=300)

tracker_app = Tracker(tracker_frame)
stopwatch_app = Stopwatch(stopwatch_frame)

tracker_back_button = make_button(tracker_frame, "⬅️", show_menu, width=4, height=1)
tracker_back_button.place(x=20, y=20)
tracker_back_button.lift()
tracker_app.back_button = tracker_back_button

stopwatch_back_button = make_button(stopwatch_frame, "⬅️", show_menu, width=4, height=1)
stopwatch_back_button.place(x=20, y=20)
stopwatch_back_button.lift()

tracker_button = make_button(menu_frame, "📁", show_tracker)
tracker_button.place(x=130, y=100)

stopwatch_button = make_button(menu_frame, "⏱️", show_stopwatch)
stopwatch_button.place(x=130, y=209.5)

show_menu()
window.update_idletasks()
window.deiconify()
window.mainloop()
