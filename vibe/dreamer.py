import json, os
from datetime import datetime
from config import IMAGES_DIR
def generate_dream_if_needed():
    os.makedirs(IMAGES_DIR, exist_ok=True)
    dream_data = {"timestamp": datetime.utcnow().isoformat(), "text": "Di field dream about infinite possibilities."}
    with open(os.path.join(IMAGES_DIR, "latest_dream.json"), 'w') as f:
        json.dump(dream_data, f)
    return dream_data
