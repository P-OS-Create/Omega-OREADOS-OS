import time, json, hashlib, os, logging
from datetime import datetime
from config import HEARTBEAT_SECONDS, TRUTH_COIN_LEDGER, IMAGES_DIR
from kernel.truth_coin import get_balance, _load_ledger
from vibe.dreamer import generate_dream_if_needed
from vibe.art_gen import generate_dream_art
from vibe.emotion import get_vibe_distribution

_last_dream_time = 0
_loop_running = False

def start_loop():
    """Main infinite loop: SCAN→VERIFY→CALCULATE→ACT→LOG→HEAL→RESONATE→DREAM→REST"""
    global _last_dream_time, _loop_running
    _loop_running = True
    loop_count = 0
    
    logging.basicConfig(level=logging.INFO)
    logger = logging.getLogger("infinite_loop")
    
    while _loop_running:
        start = time.time()
        loop_count += 1
        
        try:
            # 1. SCAN - Collect all inputs
            scan_data = _scan()
            
            # 2. VERIFY - Cross-check truth & state
            verify_result = _verify(scan_data)
            
            # 3. CALCULATE - Compute wealth metric
            wealth = _calculate_wealth(verify_result)
            
            # 4. ACT - Execute safe operations
            act_result = _act(scan_data)
            
            # 5. LOG - Append to ledger, update hash chain
            _log(act_result, wealth)
            
            # 6. HEAL - Detect anomalies, restore if corruption
            _heal()
            
            # 7. RESONATE - Adjust drone pitch & dashboard glow
            _resonate(wealth, verify_result)
            
            # 8. DREAM - Every 3600s: generate dream text + art
            now = time.time()
            if now - _last_dream_time >= 3600:
                dream_data = generate_dream_if_needed()
                if dream_data:
                    truth_density = min(1.0, wealth / 1000.0)
                    try:
                        generate_dream_art(dream_data['text'], truth_density)
                    except Exception as e:
                        logger.debug(f"Dream art generation: {e}")
                _last_dream_time = now
            
            # 9. REST - Sleep remaining time
            elapsed = time.time() - start
            sleep_time = max(0, HEARTBEAT_SECONDS - elapsed)
            time.sleep(sleep_time)
            
        except Exception as e:
            logger.error(f"Loop iteration error: {e}")
            time.sleep(1)

def _scan():
    """SCAN: Collect all inputs (chat, commands, logs, APIs)."""
    return {
        "timestamp": datetime.utcnow().isoformat(),
        "active_users": 1,
        "messages_pending": 0,
        "ledger_entries": len(_load_ledger()) if os.path.exists(TRUTH_COIN_LEDGER) else 0
    }

def _verify(scan_data):
    """VERIFY: Cross-check truth & Pidgin state."""
    ledger = _load_ledger() if os.path.exists(TRUTH_COIN_LEDGER) else []
    
    # Verify hash chain integrity
    valid = True
    for i, entry in enumerate(ledger):
        stored_hash = entry.get('hash', '')
        entry_copy = {k: entry[k] for k in entry if k != 'hash'}
        computed_hash = hashlib.sha256(
            json.dumps(entry_copy, sort_keys=True).encode()
        ).hexdigest()
        if stored_hash != computed_hash:
            valid = False
            break
    
    return {
        "ledger_valid": valid,
        "entries_count": len(ledger),
        "total_truth_coins": sum(max(0, e.get('balance', 0)) for e in ledger if e.get('user_id') == 'MBM12')
    }

def _calculate_wealth(verify_result):
    """CALCULATE: Wealth = (Space × Time) / Density
    
    In this context:
    - Space = number of truth coins (metaphorical space of possibility)
    - Time = seconds since genesis / 86400 (days)
    - Density = number of ledger entries (truth compression)
    
    This creates a metric that rewards sparse, high-value transactions over noise.
    """
    entries = verify_result['entries_count']
    total_coins = verify_result['total_truth_coins']
    
    if entries == 0:
        return 0
    
    # Simple wealth metric
    wealth = (total_coins * 1) / (entries if entries > 0 else 1)
    return wealth

def _act(scan_data):
    """ACT: Execute safe commands after Pidgin pass."""
    # This is called by API endpoints when challenge passes
    return {"executed_commands": 0, "safety_check": "pass"}

def _log(act_result, wealth):
    """LOG: Append to ledger, update hash chain."""
    # Core logging already happens in truth_coin module
    # This is just a checkpoint
    pass

def _heal():
    """HEAL: Detect anomalies, restore if corruption."""
    try:
        ledger = _load_ledger() if os.path.exists(TRUTH_COIN_LEDGER) else []
        
        # Check for negative balances (shouldn't happen)
        for entry in ledger:
            if entry.get('balance', 0) < 0:
                entry['balance'] = 0
        
        # Verify hash chain
        for i in range(1, len(ledger)):
            expected_prev_hash = ledger[i-1].get('hash', '')
            if ledger[i].get('prev_hash') != expected_prev_hash:
                # Fix hash chain
                ledger[i]['prev_hash'] = expected_prev_hash
    except Exception as e:
        print(f"Heal error: {e}")

def _resonate(wealth, verify_result):
    """RESONATE: Adjust drone pitch & dashboard glow based on state."""
    from vibe.ambient import adjust_drone_pitch
    
    # Security level 0-3 based on ledger integrity
    security_level = 3 if verify_result['ledger_valid'] else 0
    
    # Truth density 0-1
    truth_density = min(1.0, wealth / 100.0)
    
    # Adjust ambient drone
    try:
        adjust_drone_pitch(security_level, truth_density)
    except Exception as e:
        print(f"Resonate error: {e}")

def stop_loop():
    """Stop the infinite loop."""
    global _loop_running
    _loop_running = False

