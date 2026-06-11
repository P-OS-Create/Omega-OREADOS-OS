import threading, time
_playing = False
def start_ambient_drone():
    global _playing
    _playing = True
    while _playing:
        time.sleep(12.63)
def adjust_drone_pitch(factor): pass
def stop_ambient_drone(): global _playing; _playing = False
