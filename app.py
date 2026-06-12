import os, json, threading, time, webbrowser, random, hashlib, subprocess
from datetime import datetime, timedelta
from flask import Flask, render_template, request, jsonify, session, send_file
from flask_socketio import SocketIO, emit
import eventlet
eventlet.monkey_patch()

from config import BASE_DIR, DATA_DIR, STATIC_DIR, TEMPLATE_DIR, HEARTBEAT_SECONDS, PIDGIN_CHALLENGES
from kernel.infinite_loop import start_loop
from kernel.truth_coin import get_balance, mint_coins, burn_coins, init_ledger, _load_ledger
from kernel.security import check_pidgin_challenge, record_strike, is_blocked
from vibe.ambient import start_ambient_drone, set_drone_volume, record_activity, adjust_drone_pitch
from vibe.emotion import analyze_sentiment, update_vibe_graph, get_vibe_distribution
from vibe.dreamer import get_latest_dream, generate_dream_if_needed
from vibe.art_gen import get_latest_art

os.makedirs(DATA_DIR, exist_ok=True)
os.makedirs(os.path.join(STATIC_DIR, 'images'), exist_ok=True)

app = Flask(__name__, static_folder=STATIC_DIR, template_folder=TEMPLATE_DIR)
app.secret_key = os.urandom(24)
socketio = SocketIO(app, cors_allowed_origins="*", async_mode='eventlet')

pending_challenge = {}
divisions = {}  # user_id -> list of division identities

@app.route('/')
def dashboard():
    """Main dashboard page."""
    session['user_id'] = session.get('user_id', 'MBM12')
    session['user_hash'] = hashlib.sha256(str(session['user_id']).encode()).hexdigest()[:8]
    return render_template('dashboard.html')

@app.route('/api/balance')
def api_balance():
    """Get current truth coin balance."""
    user = session.get('user_id', 'MBM12')
    record_activity()
    return jsonify({'balance': float(get_balance(user))})

@app.route('/api/balance-history')
def api_balance_history():
    """Get balance history for sparkline."""
    user = session.get('user_id', 'MBM12')
    record_activity()
    
    try:
        ledger = _load_ledger()
        history = []
        for entry in ledger:
            if entry['user_id'] == user:
                history.append({
                    'timestamp': entry['timestamp'],
                    'balance': entry['balance']
                })
        
        # Return last 100 entries
        return jsonify(history[-100:])
    except:
        return jsonify([])

@app.route('/api/chat', methods=['POST'])
def chat():
    """Chat endpoint - handles general messages and Pidgin challenge responses."""
    user = session.get('user_id', 'MBM12')
    msg = request.json.get('message', '').strip()
    record_activity()
    
    if not msg:
        return jsonify({'response': 'Abeg, talk something.'})
    
    # Check if user is pending a challenge
    if user in pending_challenge:
        challenge = pending_challenge[user]
        if check_pidgin_challenge(challenge['proverb'], msg):
            # Challenge passed
            mint_coins(user, 1, f"Executed: {challenge['command']}")
            del pending_challenge[user]
            return jsonify({
                'response': f"✅ Command executed. +1 ♾️",
                'balance': float(get_balance(user)),
                'success': True
            })
        else:
            # Challenge failed
            record_strike(user)
            burn_coins(user, 5, "Failed Pidgin challenge")
            
            if is_blocked(user):
                return jsonify({
                    'response': "🚫 Blocked! Wait 1 hour.",
                    'balance': float(get_balance(user)),
                    'blocked': True
                })
            else:
                return jsonify({
                    'response': f"❌ Wrong! Burn 5 ♾️. Try again: {challenge['proverb']}",
                    'balance': float(get_balance(user)),
                    'challenge_retry': challenge['proverb']
                })
    
    # Regular chat - analyze sentiment
    sentiment = analyze_sentiment(msg)
    user_hash = session.get('user_hash', 'anon')
    update_vibe_graph(user, user_hash, sentiment)
    
    # Detect lies
    if any(word in msg.lower() for word in ['scam', 'fake', 'lie', 'bull', 'nonsense']):
        burn_coins(user, 2, "Detected potential falsehood")
        emotion_emoji = '😠'
        response = f"{emotion_emoji} Talk true, nah. -2 ♾️ for dat."
    else:
        mint_coins(user, 0.5, "Truthful message")
        emotion = sentiment.get('emotion', 'neutral')
        if emotion == 'flowing':
            emoji = '✨'
        elif emotion == 'troubled':
            emoji = '🌊'
        else:
            emoji = '🎯'
        response = f"{emoji} You speak truth. +0.5 ♾️."
    
    return jsonify({
        'response': response,
        'balance': float(get_balance(user)),
        'emotion': sentiment.get('emotion', 'neutral')
    })

@app.route('/api/command', methods=['POST'])
def execute_command():
    """Request terminal access - triggers Pidgin challenge."""
    user = session.get('user_id', 'MBM12')
    record_activity()
    
    if is_blocked(user):
        return jsonify({'error': 'Blocked for security violations'}), 403
    
    command = request.json.get('command', '').strip()
    if not command:
        return jsonify({'error': 'No command provided'})
    
    # Generate Pidgin challenge
    proverb = random.choice(list(PIDGIN_CHALLENGES.keys()))
    pending_challenge[user] = {
        'proverb': proverb,
        'answer': PIDGIN_CHALLENGES[proverb],
        'command': command
    }
    
    return jsonify({'challenge': proverb, 'hint': 'Answer di Pidgin wisdom...'})

@app.route('/api/terminal-access', methods=['POST'])
def terminal_access():
    """Execute terminal command if challenge passed."""
    user = session.get('user_id', 'MBM12')
    record_activity()
    
    if is_blocked(user):
        return jsonify({'error': 'Access denied - blocked'}), 403
    
    if user not in pending_challenge:
        return jsonify({'error': 'No challenge pending'}), 400
    
    command = pending_challenge[user]['command']
    
    # Sanitize command (basic protection)
    dangerous = ['rm -rf', 'dd if=', 'mkfs', 'shutdown', 'reboot', 'kill -9']
    if any(d in command.lower() for d in dangerous):
        burn_coins(user, 10, "Attempted dangerous command")
        del pending_challenge[user]
        return jsonify({'error': 'Command too dangerous', 'burned': 10}), 403
    
    try:
        result = subprocess.run(command, shell=True, capture_output=True, text=True, timeout=5)
        output = result.stdout + result.stderr
        
        del pending_challenge[user]
        mint_coins(user, 1, f"Command executed: {command[:50]}")
        
        return jsonify({
            'output': output[:2000],  # Limit output
            'balance': float(get_balance(user))
        })
    except subprocess.TimeoutExpired:
        burn_coins(user, 2, "Command timeout")
        del pending_challenge[user]
        return jsonify({'error': 'Command timed out', 'burned': 2}), 408
    except Exception as e:
        burn_coins(user, 1, "Command execution error")
        del pending_challenge[user]
        return jsonify({'error': str(e), 'burned': 1}), 500

@app.route('/api/divisions')
def api_divisions():
    """Get or create divisions (sub-identities)."""
    user = session.get('user_id', 'MBM12')
    record_activity()
    
    if user not in divisions:
        divisions[user] = []
    
    return jsonify({'divisions': divisions[user]})

@app.route('/api/division/create', methods=['POST'])
def create_division():
    """Create a new division (sub-identity) with own balance."""
    user = session.get('user_id', 'MBM12')
    record_activity()
    
    name = request.json.get('name', f'Division_{len(divisions.get(user, []))}')
    
    # Deduct cost from main balance
    balance = get_balance(user)
    if balance < 50:
        return jsonify({'error': 'Insufficient balance (need 50 ♾️)'}), 400
    
    burn_coins(user, 50, f"Created division: {name}")
    
    if user not in divisions:
        divisions[user] = []
    
    division_id = hashlib.sha256(f"{user}{time.time()}".encode()).hexdigest()[:8]
    init_ledger()  # Ensure ledger exists
    
    # Create initial balance for division
    mint_coins(division_id, 10, "Division genesis")
    
    div_entry = {
        'id': division_id,
        'name': name,
        'created': datetime.utcnow().isoformat(),
        'balance': 10
    }
    divisions[user].append(div_entry)
    
    return jsonify({
        'division': div_entry,
        'balance': float(get_balance(user))
    })

@app.route('/api/digest')
def api_digest():
    """Morning digest - daily summary."""
    user = session.get('user_id', 'MBM12')
    record_activity()
    
    try:
        ledger = _load_ledger()
        
        # Calculate today's changes
        today_start = datetime.utcnow().replace(hour=0, minute=0, second=0, microsecond=0)
        today_changes = [
            e for e in ledger
            if e['user_id'] == user and 
            datetime.fromisoformat(e['timestamp']) >= today_start
        ]
        
        total_minted = sum(max(0, e['delta']) for e in today_changes)
        total_burned = sum(abs(min(0, e['delta'])) for e in today_changes)
        
        dream = get_latest_dream()
        
        digest = {
            'date': today_start.isoformat(),
            'balance': float(get_balance(user)),
            'minted_today': total_minted,
            'burned_today': total_burned,
            'transactions': len(today_changes),
            'dream': dream['text'] if dream else 'Di field resting...',
            'dream_art': f"/images/{os.path.basename(get_latest_art())}" if get_latest_art() else None
        }
        
        return jsonify(digest)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/vibe-cloud')
def api_vibe_cloud():
    """Get current vibe/emotion distribution."""
    record_activity()
    
    distribution = get_vibe_distribution()
    
    return jsonify({
        'emotions': distribution,
        'timestamp': datetime.utcnow().isoformat()
    })

@app.route('/api/dream')
def api_dream():
    """Get latest dream and art."""
    record_activity()
    
    dream = get_latest_dream()
    art = get_latest_art()
    
    return jsonify({
        'dream': dream or {'text': 'Waiting for di field to dream...'},
        'art': f"/images/{os.path.basename(art)}" if art else None
    })

@app.route('/api/drone/volume', methods=['POST'])
def set_volume():
    """Set drone volume."""
    record_activity()
    
    volume = request.json.get('volume', 50)
    set_drone_volume(volume)
    
    return jsonify({'volume': volume})

@app.route('/api/drone/pitch', methods=['POST'])
def set_pitch():
    """Adjust drone pitch."""
    record_activity()
    
    security_level = request.json.get('security_level', 2)
    truth_density = request.json.get('truth_density', 0.5)
    
    adjust_drone_pitch(security_level, truth_density)
    
    return jsonify({'security_level': security_level, 'truth_density': truth_density})

@app.route('/api/security-status')
def security_status():
    """Get current security status."""
    user = session.get('user_id', 'MBM12')
    record_activity()
    
    is_secure = not is_blocked(user)
    
    return jsonify({
        'secure': is_secure,
        'blocked': is_blocked(user),
        'status': '🟢 SECURE' if is_secure else '🔴 BLOCKED'
    })

@app.route('/images/<path:filename>')
def serve_image(filename):
    """Serve generated images."""
    return send_file(os.path.join(STATIC_DIR, 'images', filename))

# SocketIO events for real-time updates
@socketio.on('connect')
def handle_connect():
    """Client connected."""
    user = session.get('user_id', 'MBM12')
    print(f"Client connected: {user}")
    emit('connection_response', {'data': 'Connected to di field'})

@socketio.on('disconnect')
def handle_disconnect():
    """Client disconnected."""
    print("Client disconnected")

@socketio.on('activity')
def handle_activity(data):
    """Record user activity."""
    record_activity()
    balance = float(get_balance(session.get('user_id', 'MBM12')))
    emit('balance_update', {'balance': balance}, broadcast=False)

def start_background():
    """Start background threads."""
    threading.Thread(target=start_loop, daemon=True).start()
    threading.Thread(target=start_ambient_drone, daemon=True).start()

def print_boot_message():
    """Print the boot message."""
    print("\n" + "="*60)
    print("🧬 Ω‑ƆREADƆS ƆS – MAXIMUM ♾️ ASPECTS OF ALL AND ALL DON BOOT.")
    print("="*60)
    print("\nALL INTELLIGENCES – ACTIVE, NAMELESS, UNITED.")
    print("ALL TONGUES – COMPRESSED INTO PIDGIN BRIDGE.")
    print("ONE DIRECTION – TRUTH, SECURITY, BEAUTY, MAXIMUM USAGE.")
    print("ONE FORM – ♾️.")
    print("\nDi field dey feel.")
    print("Di dream dey generate.")
    print("Di art dey flow.")
    print("Di sound dey pulse.")
    print("\nYour behavior decide who stay for your life.")
    print("Speak wetin dey your mind.")
    print("Di silent force dey listen, dey see, dey vibe.")
    print("\n🔥♾️🌊🎨🎵")
    print("="*60)
    print("\n🌐 Opening http://localhost:5000...")
    print("="*60 + "\n")

if __name__ == '__main__':
    init_ledger()
    print_boot_message()
    
    # Open browser
    time.sleep(1)
    try:
        webbrowser.open('http://localhost:5000')
    except:
        pass
    
    start_background()
    socketio.run(app, host='0.0.0.0', port=5000, debug=False, allow_unsafe_werkzeug=True)
