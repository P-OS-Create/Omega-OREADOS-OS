import json, os, time
from difflib import SequenceMatcher
from config import SECURITY_LOG, PIDGIN_CHALLENGES, ANSWER_SIMILARITY_THRESHOLD, MAX_STRIKES, STRIKE_TIMEOUT_HOURS
_strikes = {}
def _load_log():
    if not os.path.exists(SECURITY_LOG):
        with open(SECURITY_LOG, 'w') as f: json.dump([], f)
        return []
    with open(SECURITY_LOG, 'r') as f: return json.load(f)
def _append_event(event):
    log = _load_log()
    log.append(event)
    with open(SECURITY_LOG, 'w') as f: json.dump(log[-1000:], f, indent=2)
def check_pidgin_challenge(proverb, user_answer):
    correct = PIDGIN_CHALLENGES.get(proverb, "")
    if not correct: return False
    ratio = SequenceMatcher(None, user_answer.lower().strip(), correct.lower().strip()).ratio()
    return ratio >= ANSWER_SIMILARITY_THRESHOLD
def record_strike(user_id):
    now = time.time()
    count, first = _strikes.get(user_id, (0, now))
    if now - first > STRIKE_TIMEOUT_HOURS * 3600:
        count = 1
        first = now
    else:
        count += 1
    _strikes[user_id] = (count, first)
    _append_event({"timestamp": now, "user_id": user_id, "strikes": count})
def is_blocked(user_id):
    if user_id not in _strikes: return False
    count, first = _strikes[user_id]
    if count >= MAX_STRIKES and (time.time() - first) < STRIKE_TIMEOUT_HOURS * 3600:
        return True
    if count >= MAX_STRIKES:
        del _strikes[user_id]
    return False
