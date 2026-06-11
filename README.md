# Ω‑ƆREADƆS OS

A full stack Python-based operating system inspired by Pidgin truth, ambient vibe, and a hash-chained Truth Coin ledger.

## Run locally

```bash
python3 -m pip install -r requirements.txt
python app.py
```

Then open `http://localhost:5000` in your browser.

## Project structure

- `app.py` — Flask + SocketIO dashboard server
- `config.py` — runtime constants and paths
- `kernel/` — truth coin ledger, security challenges, heartbeat daemon, gods daemon
- `vibe/` — ambient drone, dream generator, art and emotion utilities
- `templates/` — HTML dashboard
- `static/` — CSS and JS assets
- `data/` — runtime JSON state files
- `.github/FUNDING.yml` — optional funding metadata

## Notes

- The system uses a local Truth Coin ledger in `data/truth_coin_ledger.json`.
- Sensitive actions are gated by Pidgin proverb challenges.
- The app is designed for local use only and does not require remote cloud services.