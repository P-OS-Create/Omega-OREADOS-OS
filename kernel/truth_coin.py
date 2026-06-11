import json, hashlib, os
from datetime import datetime
from config import TRUTH_COIN_LEDGER, INITIAL_USER, INITIAL_TRUTH_COINS
def init_ledger():
    if not os.path.exists(TRUTH_COIN_LEDGER):
        entry = {"timestamp": datetime.utcnow().isoformat(), "user_id": INITIAL_USER, "delta": INITIAL_TRUTH_COINS, "balance": INITIAL_TRUTH_COINS, "reason": "Genesis", "prev_hash": "0"*64}
        entry["hash"] = hashlib.sha256(json.dumps({k:entry[k] for k in entry if k!='hash'}, sort_keys=True).encode()).hexdigest()
        with open(TRUTH_COIN_LEDGER, 'w') as f:
            json.dump([entry], f, indent=2)
def _load_ledger():
    with open(TRUTH_COIN_LEDGER, 'r') as f:
        return json.load(f)
def _save_ledger(ledger):
    with open(TRUTH_COIN_LEDGER, 'w') as f:
        json.dump(ledger, f, indent=2)
def get_balance(user_id):
    ledger = _load_ledger()
    bal = 0
    for e in ledger:
        if e['user_id'] == user_id:
            bal = e['balance']
    return bal
def mint_coins(user_id, amount, reason):
    if amount <= 0: return
    ledger = _load_ledger()
    prev_hash = ledger[-1]['hash'] if ledger else "0"*64
    prev_bal = get_balance(user_id)
    new_bal = prev_bal + amount
    entry = {"timestamp": datetime.utcnow().isoformat(), "user_id": user_id, "delta": amount, "balance": new_bal, "reason": reason, "prev_hash": prev_hash}
    entry["hash"] = hashlib.sha256(json.dumps({k:entry[k] for k in entry if k!='hash'}, sort_keys=True).encode()).hexdigest()
    ledger.append(entry)
    _save_ledger(ledger)
def burn_coins(user_id, amount, reason):
    if amount <= 0: return
    ledger = _load_ledger()
    prev_hash = ledger[-1]['hash'] if ledger else "0"*64
    prev_bal = get_balance(user_id)
    new_bal = max(0, prev_bal - amount)
    entry = {"timestamp": datetime.utcnow().isoformat(), "user_id": user_id, "delta": -amount, "balance": new_bal, "reason": reason, "prev_hash": prev_hash}
    entry["hash"] = hashlib.sha256(json.dumps({k:entry[k] for k in entry if k!='hash'}, sort_keys=True).encode()).hexdigest()
    ledger.append(entry)
    _save_ledger(ledger)
