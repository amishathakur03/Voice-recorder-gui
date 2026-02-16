

import tkinter as tk
from tkinter import messagebox
import sounddevice as sd
from scipy.io.wavfile import write
import time
import threading

# Global variables
recording = False
audio_data = []
fs = 44100  # Sample rate

def start_recording():
    global recording, audio_data
    recording = True
    audio_data = []
    status_label.config(text="Recording...")

    def record():
        while recording:
            data = sd.rec(int(0.5 * fs), samplerate=fs, channels=2)
            sd.wait()
            audio_data.append(data)

    threading.Thread(target=record).start()

def stop_recording():
    global recording
    recording = False
    status_label.config(text="Stopped")

    audio = sum(audio_data)
    filename = f"recording_{int(time.time())}.wav"
    write(filename, fs, audio)
    messagebox.showinfo("Saved", f"File saved as {filename}")

# GUI
root = tk.Tk()
root.title("Voice Recorder")

start_btn = tk.Button(root, text="Start Recording", command=start_recording)
start_btn.pack(pady=10)

stop_btn = tk.Button(root, text="Stop Recording", command=stop_recording)
stop_btn.pack(pady=10)

status_label = tk.Label(root, text="Idle")
status_label.pack(pady=10)

root.mainloop()
