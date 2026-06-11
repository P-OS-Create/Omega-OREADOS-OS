import os
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, 'data')
STATIC_DIR = os.path.join(BASE_DIR, 'static')
TEMPLATE_DIR = os.path.join(BASE_DIR, 'templates')
IMAGES_DIR = os.path.join(STATIC_DIR, 'images')
HEARTBEAT_SECONDS = 12.83
TRUTH_COIN_LEDGER = os.path.join(DATA_DIR, 'truth_coin_ledger.json')
SECURITY_LOG = os.path.join(DATA_DIR, 'security_silent.json')
VIBE_GRAPH = os.path.join(DATA_DIR, 'vibe_graph.json')
PIDGIN_CHALLENGES = {
    "Wetin di deep water spirit say about slow money?": "better than fast trouble",
    "How di wise fowl dey cross road?": "e dey look both sides before jump",
}
INITIAL_TRUTH_COINS = 100
INITIAL_USER = "MBM12"
ANSWER_SIMILARITY_THRESHOLD = 0.7
MAX_STRIKES = 3
STRIKE_TIMEOUT_HOURS = 1
DRONE_BASE_FREQ = 144.0
DRONE_PITCH_RANGE = 5.0
OLLAMA_MODEL = "llama3.2:3b"
OLLAMA_URL = "http://localhost:11434"
USE_GPU = False
ART_MODEL_ID = "runwayml/stable-diffusion-v1-5"
