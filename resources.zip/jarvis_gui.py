import tkinter as tk
import os
import threading
import time

# Voice Engine Path (extracted in C drive)
VOICE_PATH = r"C:\Users\Public\GhostAI\voice_engine\espeak.exe"

def speak_male(text):
    # Male voice trigger
    os.system(f'{VOICE_PATH} -p 20 -s 145 "{text}"')

class JarvisLive:
    def __init__(self, root):
        self.root = root
        self.root.title("JARVIS")
        self.root.attributes("-topmost", True)
        self.root.overrideredirect(True) # No borders
        self.root.geometry("250x250+1000+400") # Corner position
        self.root.config(bg='black')

        # Modern Glowing Ring (Gemini Live Style)
        self.canvas = tk.Canvas(root, width=250, height=250, bg='black', highlightthickness=0)
        self.canvas.pack()
        self.ring = self.canvas.create_oval(50, 50, 200, 200, outline='#00f2ff', width=5)
        self.label = self.canvas.create_text(125, 125, text="JARVIS", fill="#00f2ff", font=("Orbitron", 14, "bold"))

        self.is_listening = True
        self.animate()
        
        # Start Jarvis greeting
        threading.Thread(target=lambda: speak_male("Ghost AI active. I am listening sir.")).start()

    def animate(self):
        # Pulse effect like an AI brain
        for i in range(5, 15):
            self.canvas.itemconfig(self.ring, width=i/2)
            self.root.update()
            time.sleep(0.05)
        self.root.after(100, self.animate)

# Launch UI
if __name__ == "__main__":
    root = tk.Tk()
    app = JarvisLive(root)
    root.mainloop()
