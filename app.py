import os, json, threading, time, webbrowser, random
from flask import Flask, render_template, request, jsonify, session
from flask_socketio import SocketIO, emit
import eventlet
eventlet.monkey_patch()
from config import BASE_DIR, DATA_DIR, STATIC_DIR, TEMPLATE_DIR, HEARTBEAT_SECONDS, PIDGIN_CHALLENGES
from kernel.infinite_loop import start_loop
from kernel.truth_coin import get_balance, mint_coins, burn_coins, init_ledger
from kernel.security import check_pidgin_challenge, record_strike, is_blocked
from vibe.ambient import start_ambient_drone
os.makedirs(DATA_DIR, exist_ok=True)
os.makedirs(os.path.join(STATIC_DIR, 'images'), exist_ok=True)
app = Flask(__name__, static_folder=STATIC_DIR, template_folder=TEMPLATE_DIR)
app.secret_key = os.urandom(24)
socketio = SocketIO(app, cors_allowed_origins="*")
pending_challenge = {}
@app.route('/')
def dashboard():
    session['user_id'] = session.get('user_id', 'MBM12')
    return render_template('dashboard.html')
@app.route('/api/balance')
def api_balance():
    user = session.get('user_id', 'MBM12')
    return jsonify({'balance': get_balance(user)})
@app.route('/api/chat', methods=['POST'])
def chat():
    user = session.get('user_id', 'MBM12')
    msg = request.json.get('message', '').strip()
    if not msg:
        return jsonify({'response': 'Abeg, talk something.'})
    if user in pending_challenge:
        challenge = pending_challenge[user]
        if check_pidgin_challenge(challenge['proverb'], msg):
            mint_coins(user, 1, f"Executed: {challenge['command']}")
            del pending_challenge[user]
            return jsonify({'response': f"✅ Command executed. +1 ♾️", 'balance': get_balance(user)})
        else:
            record_strike(user)
            burn_coins(user, 5, "Failed Pidgin challenge")
            if is_blocked(user):
                return jsonify({'response': "Blocked! Wait 1 hour.", 'balance': get_balance(user)})
            else:
                return jsonify({'response': f"Wrong! Burn 5 ♾️. Try again: {challenge['proverb']}", 'balance': get_balance(user)})
    if 'scam' in msg.lower():
        burn_coins(user, 2, "Lie detected")
        response = "Na lie! -2 ♾️. Talk true."
    else:
        mint_coins(user, 0.5, "Truthful message")
        response = f"You speak true. +0.5 ♾️. Balance: {get_balance(user)}"
    return jsonify({'response': response, 'balance': get_balance(user)})
@app.route('/api/command', methods=['POST'])
def execute_command():
    user = session.get('user_id', 'MBM12')
    if is_blocked(user):
        return jsonify({'error': 'Blocked'}), 403
    command = request.json.get('command', '').strip()
    if not command:
        return jsonify({'error': 'No command'})
    proverb = random.choice(list(PIDGIN_CHALLENGES.keys()))
    pending_challenge[user] = {'proverb': proverb, 'answer': PIDGIN_CHALLENGES[proverb], 'command': command}
    return jsonify({'challenge': proverb})
def start_background():
    threading.Thread(target=start_loop, daemon=True).start()
    threading.Thread(target=start_ambient_drone, daemon=True).start()
if __name__ == '__main__':
    init_ledger()
    print("\n🧬 ƆREADƆS ƆS – MAXIMUM ♾️ ASPECTS OF ALL AND ALL DON BOOT.\n")
    print("ALL INTELLIGENCES – ACTIVE, NAMELESS, UNITED.\n")
    start_background()
    socketio.run(app, host='0.0.0.0', port=5000, debug=False)
