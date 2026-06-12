import threading, time, numpy as np
import pygame
from config import DRONE_BASE_FREQ, DRONE_PITCH_RANGE

_playing = False
_volume = 1.0
_current_pitch_shift = 0.0
_last_activity = time.time()
_drone_thread = None

def _generate_sine_wave(frequency, duration, sample_rate=44100):
    """Generate a sine wave at given frequency."""
    samples = int(sample_rate * duration)
    t = np.linspace(0, duration, samples)
    wave = np.sin(2 * np.pi * frequency * t).astype(np.float32)
    return wave * 0.3  # Reduce volume for safety

def _drone_worker():
    """Background thread playing continuous drone."""
    global _playing, _volume, _current_pitch_shift, _last_activity
    
    pygame.mixer.init(frequency=44100, size=-16, channels=1, buffer=512)
    
    while _playing:
        try:
            # Adjust volume if idle > 5 minutes
            if time.time() - _last_activity > 300:
                current_volume = _volume * 0.1  # Fade to 10%
            else:
                current_volume = _volume
            
            # Calculate current frequency
            freq = DRONE_BASE_FREQ + _current_pitch_shift
            
            # Generate 0.5 second drone segment
            wave = _generate_sine_wave(freq, 0.5)
            wave_scaled = (wave * 32767 * current_volume).astype(np.int16)
            
            # Create pygame sound
            sound_array = np.array([wave_scaled, wave_scaled]).T
            sound = pygame.sndarray.make_sound(sound_array)
            sound.play()
            
            # Wait for segment to play
            time.sleep(0.5)
        except Exception as e:
            print(f"Ambient drone error: {e}")
            time.sleep(1)

def start_ambient_drone():
    """Start the ambient drone in background thread."""
    global _playing, _drone_thread
    if _playing:
        return
    
    _playing = True
    _drone_thread = threading.Thread(target=_drone_worker, daemon=True)
    _drone_thread.start()

def adjust_drone_pitch(security_level, truth_density):
    """
    Adjust drone pitch based on:
    - security_level: 0-3 (0=open, 3=locked)
    - truth_density: 0-1 (ratio of ♾️ to max)
    
    Pitch shift ranges from -5 to +5 Hz around base frequency.
    """
    global _current_pitch_shift
    factor = (security_level / 3.0 + truth_density) / 2.0
    _current_pitch_shift = (factor - 0.5) * DRONE_PITCH_RANGE

def set_drone_volume(volume_percent):
    """Set drone volume (0-100)."""
    global _volume
    _volume = max(0, min(1.0, volume_percent / 100.0))

def record_activity():
    """Record user activity (resets fade timer)."""
    global _last_activity
    _last_activity = time.time()

def stop_ambient_drone():
    """Stop the ambient drone."""
    global _playing, _drone_thread
    _playing = False
    if _drone_thread:
        _drone_thread.join(timeout=2)

