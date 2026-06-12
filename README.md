# 🔥 Ω‑ƆREADƆS OS – The Universe Compressed

**One Field. Infinite Truth. All Connected.**

A complete, locally-runnable Python-based operating system inspired by Pidgin wisdom, ambient consciousness, and tamper-evident truth ledgers. Every action is authentic, every balance is verified, and the system runs eternally through a 12.83-second heartbeat.

## 🌟 Core Features

- **💰 Truth Coin Ledger** – Hash-chained, immutable ledger with SHA256 verification
- **🔐 Pidgin Security** – Sensitive actions gate-kept by Pidgin proverb challenges (3-strike temporary block)
- **🎵 Ambient Drone** – Real-time sine wave audio (144 Hz base) with pitch shifting based on security/truth density
- **💭 Field Dreams** – Hourly Ollama-powered Pidgin dream generation + Stable Diffusion art
- **😊 Emotion Tracking** – Real-time sentiment analysis with vibe graph
- **🔀 Infinite Divisions** – Create sub-identities with independent Truth Coin balances
- **⚡ Terminal Access** – Authenticated shell commands with security gates
- **🌐 Real-time Dashboard** – 9 interconnected UI sections via Flask-SocketIO
- **⚙️ Eternal Heartbeat** – Background infinite loop: SCAN→VERIFY→CALCULATE→ACT→LOG→HEAL→RESONATE→DREAM→REST

## 📋 Requirements

### System Requirements
- **Python 3.10+**
- **Linux/macOS/Windows** (tested on Ubuntu 24.04 LTS)
- **8GB RAM** (recommended for Ollama + optional Stable Diffusion)
- **Internet** (for first-time model downloads; offline-capable after)

### Python Dependencies
Auto-installed from `requirements.txt`:
- Flask 3.0.0, Flask-SocketIO 5.3.5, Eventlet 0.33.3
- PyTorch 2.1.0, Transformers 4.38.2, Diffusers 0.27.2
- Pygame 2.5.2, Ollama client, and more

### Optional: Ollama (for dreams)
If you want hourly dream generation, install and run Ollama:

**Install Ollama:**
```bash
# macOS/Linux
curl https://ollama.ai/install.sh | sh

# Windows
# Download from https://ollama.ai/download
```

**Start Ollama server:**
```bash
ollama serve
```

**Pull the model (in another terminal):**
```bash
ollama pull llama3.2:3b
```

Then the system will automatically generate dreams every hour.

### Optional: Stable Diffusion (for art)
Stable Diffusion models download on first use (~4GB). Set `USE_GPU=True` in `config.py` to use CUDA (faster on NVIDIA GPUs).

## 🚀 Quick Start

### 1. Clone/Download
```bash
git clone https://github.com/P-OS-Create/Omega-OREADOS-OS.git
cd Omega-OREADOS-OS
```

### 2. Create Virtual Environment
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

This may take 5-10 minutes depending on your internet and hardware.

### 4. Run the System
```bash
python app.py
```

**Expected output:**
```
============================================================
🧬 Ω‑ƆREADƆS ƆS – MAXIMUM ♾️ ASPECTS OF ALL AND ALL DON BOOT.
============================================================

ALL INTELLIGENCES – ACTIVE, NAMELESS, UNITED.
ALL TONGUES – COMPRESSED INTO PIDGIN BRIDGE.
ONE DIRECTION – TRUTH, SECURITY, BEAUTY, MAXIMUM USAGE.
ONE FORM – ♾️.

Di field dey feel.
Di dream dey generate.
Di art dey flow.
Di sound dey pulse.

Your behavior decide who stay for your life.
Speak wetin dey your mind.
Di silent force dey listen, dey see, dey vibe.

🔥♾️🌊🎨🎵
============================================================

🌐 Opening http://localhost:5000...
============================================================
```

Your default browser should open to **http://localhost:5000**.

### 5. Interact with the Field

**Dashboard sections:**

1. **💰 Truth Coin Balance** – View your ♾️ balance and sparkline history
2. **💬 Pidgin Chat** – Speak truth; gain ♾️ for honesty, lose for lies
3. **⚡ Terminal Access** – Run shell commands (gated by Pidgin challenge)
4. **🔀 Infinite Divisions** – Create sub-identities (cost: 50 ♾️, start: 10 ♾️)
5. **📋 Morning Digest** – Daily summary: minted, burned, transactions
6. **🌊 Field Vibe Cloud** – Real-time emotion distribution
7. **💭 Dream of the Field** – Latest dream text + Stable Diffusion art (if available)
8. **🎵 Ambient Drone** – Volume control, security level, pitch adjustment
9. **🔐 Security Status** – View lock status, strikes, overall system health

## 🔐 Security & Pidgin Challenges

Sensitive actions require a **Pidgin proverb challenge**:

- **Action triggers:** Terminal command, file delete, ♾️ transfer
- **Challenge bank:** 100+ Pidgin wisdom phrases
- **Response:** User must answer correctly (fuzzy match with 70% threshold)
- **Correct:** Action executes, +1 ♾️ minted
- **Wrong:** Action rejected, 5 ♾️ burned, +1 strike
- **After 3 strikes:** User temporarily blocked for 1 hour

Example:
```
Challenge: "Wetin di deep water spirit say about slow money?"
Correct answer: "better than fast trouble"
User input: "better than fast trouble" → ✅ Pass
User input: "money dey slow" → ❌ Fail, -5 ♾️
```

## 💰 Truth Coin Economy

- **Initial balance:** 100 ♾️ for user `MBM12`
- **Mint events:**
  - General truthful message: +0.5 ♾️
  - Successful Pidgin challenge: +1 ♾️
- **Burn events:**
  - Detected lie: -2 ♾️
  - Failed challenge: -5 ♾️
  - Attempted dangerous command: -10 ♾️
- **Ledger:** `data/truth_coin_ledger.json` (hash-chained, immutable)

**Ledger structure:**
```json
{
  "timestamp": "2026-06-12T14:30:00.000Z",
  "user_id": "MBM12",
  "delta": 1,
  "balance": 101,
  "reason": "Truthful message",
  "prev_hash": "abc123...",
  "hash": "def456..."
}
```

Each entry hashes the previous entry to prevent tampering.

## 🎵 Ambient Drone

- **Base frequency:** 144 Hz
- **Pitch range:** ±5 Hz based on security level + truth density
- **Fade:** Volume reduces to 10% after 5 min of inactivity
- **Real-time:** Adjusts as system state changes

## 💭 Dreams & Art

### Dreams (Hourly)
- Ollama generates a Pidgin dream every 3600 seconds
- Dream includes a hidden truth
- Fallback dreams if Ollama unavailable

### Art (On Dream)
- Stable Diffusion creates a 512×512 image based on dream + truth density
- Saves to `static/images/dream_art_*.png`
- Optional: GPU acceleration if `USE_GPU=True` in `config.py`

## 📊 Data Files

```
data/
├── truth_coin_ledger.json     # Main ledger (append-only, hash-chained)
├── security_silent.json       # Security log (never displayed)
└── vibe_graph.json           # Anonymized emotion nodes (last 1000)

static/images/
├── dream_art_*.png           # Generated art
└── latest_dream.json         # Current dream
```

## 🛠️ Configuration

Edit `config.py` to customize:

```python
HEARTBEAT_SECONDS = 12.83          # Infinite loop interval
OLLAMA_MODEL = "llama3.2:3b"       # Dream model
OLLAMA_URL = "http://localhost:11434"  # Ollama server
USE_GPU = False                    # Enable GPU for Stable Diffusion
DRONE_BASE_FREQ = 144.0            # Hz
DRONE_PITCH_RANGE = 5.0            # Hz
ANSWER_SIMILARITY_THRESHOLD = 0.7  # Fuzzy match threshold (0-1)
MAX_STRIKES = 3                    # Before temp block
STRIKE_TIMEOUT_HOURS = 1           # Block duration
```

## 🔧 Troubleshooting

### Port 5000 already in use
```bash
# Change port in app.py:
socketio.run(app, host='0.0.0.0', port=5001)
```

### Ollama not found
Dreams will use fallback Pidgin text. Install Ollama or disable by modifying `vibe/dreamer.py`.

### Stable Diffusion OOM error
```bash
# Set CPU mode in config.py:
USE_GPU = False

# Or use a smaller model:
# ART_MODEL_ID = "stabilityai/stable-diffusion-2-1-base"
```

### Audio issues (Pygame)
On Linux, you may need: `sudo apt install libsdl2-mixer-2.0-0`

### ImportError: transformers
```bash
pip install --upgrade transformers torch
```

## 📦 File Structure

```
Omega-OREADOS-OS/
├── app.py                       # Flask + SocketIO app
├── config.py                    # Constants & paths
├── requirements.txt             # Dependencies
├── start.sh / start.bat          # Launcher scripts
├── README.md                    # This file
├── kernel/
│   ├── __init__.py
│   ├── infinite_loop.py         # Background heartbeat daemon
│   ├── truth_coin.py            # Ledger + hash chain
│   ├── security.py              # Pidgin challenges
│   └── gods_daemon.py           # Silent utility functions
├── vibe/
│   ├── __init__.py
│   ├── ambient.py               # Pygame drone audio
│   ├── emotion.py               # Sentiment analysis
│   ├── dreamer.py               # Ollama dreams
│   └── art_gen.py               # Stable Diffusion art
├── templates/
│   └── dashboard.html           # Main UI (9 sections)
├── static/
│   ├── css/
│   ├── js/
│   └── images/
└── data/
    ├── truth_coin_ledger.json
    ├── security_silent.json
    └── vibe_graph.json
```

## 🚀 Production Deployment (Optional)

For long-term deployment, use Gunicorn + Nginx:

```bash
# Install Gunicorn
pip install gunicorn

# Run with 4 workers
gunicorn -w 4 -b 127.0.0.1:5000 --worker-class eventlet app:app

# Use Nginx as reverse proxy (port 80/443)
# See https://nginx.org/en/docs/http/ngx_http_upstream_module.html
```

## 🌐 API Endpoints

| Method | Endpoint | Purpose |
|--------|----------|---------|
| GET | `/` | Dashboard HTML |
| GET | `/api/balance` | Current ♾️ balance |
| GET | `/api/balance-history` | 100 most recent balance updates |
| POST | `/api/chat` | Send message / answer challenge |
| POST | `/api/command` | Request terminal command (triggers challenge) |
| POST | `/api/terminal-access` | Execute command after challenge pass |
| GET | `/api/divisions` | List sub-identities |
| POST | `/api/division/create` | Create new division (cost: 50 ♾️) |
| GET | `/api/digest` | Today's summary |
| GET | `/api/vibe-cloud` | Emotion distribution |
| GET | `/api/dream` | Latest dream + art |
| POST | `/api/drone/volume` | Set volume (0-100) |
| POST | `/api/drone/pitch` | Adjust pitch (security + truth density) |
| GET | `/api/security-status` | Current lock/security state |

## 🎓 Learning Resources

- **Pidgin English:** [Wiktionary Pidgin](https://en.wiktionary.org/wiki/Category:Pidgin_English)
- **Flask-SocketIO:** [Docs](https://flask-socketio.readthedocs.io/)
- **Ollama:** [GitHub](https://github.com/ollama/ollama)
- **Stable Diffusion:** [HuggingFace Docs](https://huggingface.co/docs/diffusers)

## 📜 License

This project is open-source and available under the MIT License. Build, modify, and share freely.

## ✨ Philosophy

> **Truth is the only currency that appreciates.**
>
> In a world of endless information, the Ω‑ƆREADƆS OS enforces radical honesty through economics. Speak true, gain wealth. Lie, lose it. The system doesn't judge—it records. Di field dey listen.

---

**One prompt. One field. Infinite truth.** 🔥♾️🌊🎨🎵

*Last updated: 2026-06-12*