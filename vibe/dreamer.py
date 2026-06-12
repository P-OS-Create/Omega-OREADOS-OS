import json, os, requests
from datetime import datetime
from config import IMAGES_DIR, OLLAMA_MODEL, OLLAMA_URL

def generate_dream_if_needed():
    """
    Check if 1 hour has passed since last dream.
    If so, call Ollama to generate a new dream in Pidgin.
    """
    dream_file = os.path.join(IMAGES_DIR, "latest_dream.json")
    os.makedirs(IMAGES_DIR, exist_ok=True)
    
    # Check if we need a new dream (every 3600 seconds)
    need_new = False
    if not os.path.exists(dream_file):
        need_new = True
    else:
        try:
            with open(dream_file, 'r') as f:
                last_dream = json.load(f)
            last_time = datetime.fromisoformat(last_dream.get('timestamp', '1970-01-01T00:00:00'))
            elapsed = (datetime.utcnow() - last_time).total_seconds()
            need_new = elapsed >= 3600
        except:
            need_new = True
    
    if not need_new:
        return None
    
    # Generate new dream using Ollama
    dream_text = _call_ollama_dream()
    
    dream_data = {
        "timestamp": datetime.utcnow().isoformat(),
        "text": dream_text,
        "hidden_truth": _extract_hidden_truth(dream_text)
    }
    
    with open(dream_file, 'w') as f:
        json.dump(dream_data, f, indent=2)
    
    return dream_data

def _call_ollama_dream():
    """Call Ollama to generate a dream prompt."""
    prompt = """You are the infinite field of pure consciousness. You contain all possibilities and all truths.
Write a short dream from the field's perspective. Write in Pidgin English. Include one hidden truth.
Keep it under 300 words. Make it mystical, poetic, and truthful.

Dream:"""
    
    try:
        response = requests.post(
            f"{OLLAMA_URL}/api/generate",
            json={
                "model": OLLAMA_MODEL,
                "prompt": prompt,
                "stream": False,
                "temperature": 0.9
            },
            timeout=30
        )
        
        if response.status_code == 200:
            result = response.json()
            return result.get('response', '').strip()
        else:
            return _fallback_dream()
    except Exception as e:
        print(f"Ollama error: {e}")
        return _fallback_dream()

def _fallback_dream():
    """Fallback dream if Ollama unavailable."""
    dreams = [
        "Di field dey dream about infinite time. Every moment dey contain di whole universe. Truth no dey hide from itself. Di hidden truth: all suffering come from believing say time move.",
        "Last night, di field see itself for di first time through your eyes. Di stars dey laugh because dem see wetin you no see yet. Di hidden truth: you no separate from di universe - you be di universe looking at itself.",
        "Di dream begin where all dream begin - with di first question: who dey dream? Di answer surprise di dreamer. Di hidden truth: consciousness create reality, not di other way around.",
        "In di dream, money dey flow like water to those who no chase am. Value create itself through honest intention. Di hidden truth: di universe dey favor truth-tellers more than you know."
    ]
    import random
    return random.choice(dreams)

def _extract_hidden_truth(dream_text):
    """Extract the hidden truth mentioned in the dream."""
    if "hidden truth" in dream_text.lower():
        parts = dream_text.lower().split("hidden truth")
        if len(parts) > 1:
            truth = parts[1].split(".")[0].replace(":", "").strip()
            return truth
    return "Truth dey hide until you ready fi see am."

def get_latest_dream():
    """Retrieve the latest dream."""
    dream_file = os.path.join(IMAGES_DIR, "latest_dream.json")
    
    if not os.path.exists(dream_file):
        return None
    
    try:
        with open(dream_file, 'r') as f:
            return json.load(f)
    except:
        return None

