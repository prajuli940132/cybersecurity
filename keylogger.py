#keylogger using python

import customtkinker as ctk
import os
import glob
import time
import threading

#key logger dectection log for text file only

class KeyLoggerDetector:
    def __init__(self,gui_callback):
        self.runnning=False
        self.gui_callback=gui_callback
        self.files_state={}
    def start(self):
        self.running= True
        t=threading.Thread(target=self.monitor,daemon=True)
        t.start()
    def stop(self):
        self.running=False
    def monitor(self):
        while self.running:
            self.check_logs()
            time.sleep(5)
    def check_logs(self):
        current_dir=os.getcwd()
        for file in glob.glob(os.path.join(current_dir,"*.txt")):
            try:
                stat=os.stat(file)
                last_modified=stat.st_mtime
                size=stat.st_size

                if file not in self.files_state:
                    self.files_state[file]=(size, last_modified)
                else:
                    prev_size,prev_mtime=self.files_state[file]
                    if size !=prev_size or last_modified!= prev_mtime:
                        self.gui_callback(f"[ALERT!!] File Modified: {file}")
                        self.files_state[file]=(size,last_modified)
            except FileNotFoundError:
                continue
#code for GUI interface

class DetectorApp(ctk.CTk)
    def __init__(self):
        super.__init__(self)
        self.tittle("Keylogger Detector App for text file only")
        self.geometry("800*1200")
        ctk.set_appearrance_mode("dark")
        ctk.set_default_color_theme("red")
        self.detector=KeyLoggerDetector(self.add_alert)

        #tittle for the app
        self.label=ctk.CTkLabel(self,text="KeyLogger Detector App",font=("Arial",20,"bold"))
        self.label.pack(pady=15)
        
        #button for the app
        self.start_button=ctk.CTkButton(self,text="Start Analyzing..",font=font=("Arial",20,"bold"))