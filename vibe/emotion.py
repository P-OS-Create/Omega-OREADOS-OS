import json, os
from datetime import datetime
from config import VIBE_GRAPH

try:
    from transformers import pipeline
    sentiment_pipeline = pipeline("sentiment-analysis", model="cardiffnlp/twitter-xlm-roberta-base-sentiment")
    SENTIMENT_AVAILABLE = True
except Exception as e:
    print(f"Sentiment model not available: {e}")
    SENTIMENT_AVAILABLE = False

def analyze_sentiment(text):
    """
    Analyze sentiment of text and return emotion metrics.
    Returns dict with label (negative/neutral/positive) and score (0-1).
    """
    if not text or not SENTIMENT_AVAILABLE:
        return {"label": "neutral", "score": 0.5, "emotion": "neutral"}
    
    try:
        result = sentiment_pipeline(text[:512])[0]  # Truncate to 512 chars
        label = result['label'].lower()
        score = result['score']
        
        # Map to emotion
        if label == 'negative':
            emotion = "troubled"
            normalized_score = 0.2 + (score * 0.3)
        elif label == 'positive':
            emotion = "flowing"
            normalized_score = 0.7 + (score * 0.3)
        else:
            emotion = "neutral"
            normalized_score = 0.5
        
        return {
            "label": label,
            "score": float(score),
            "emotion": emotion,
            "normalized": normalized_score
        }
    except Exception as e:
        print(f"Sentiment analysis error: {e}")
        return {"label": "neutral", "score": 0.5, "emotion": "neutral"}

def update_vibe_graph(user_id, user_hash, sentiment):
    """
    Update anonymized vibe graph with sentiment node.
    Keeps last 1000 nodes, never stores actual user_ids.
    """
    try:
        if not os.path.exists(VIBE_GRAPH):
            nodes = []
        else:
            with open(VIBE_GRAPH, 'r') as f:
                data = json.load(f)
                nodes = data.get('nodes', [])
        
        # Add new node (anonymized)
        node = {
            "id": user_hash,
            "emotion": sentiment.get('emotion', 'neutral'),
            "score": sentiment.get('normalized', 0.5),
            "timestamp": datetime.utcnow().isoformat(),
            "size": 5 + sentiment.get('normalized', 0.5) * 10
        }
        nodes.append(node)
        
        # Keep only last 1000 nodes
        nodes = nodes[-1000:]
        
        with open(VIBE_GRAPH, 'w') as f:
            json.dump({"nodes": nodes, "updated": datetime.utcnow().isoformat()}, f, indent=2)
    except Exception as e:
        print(f"Vibe graph update error: {e}")

def get_vibe_distribution():
    """Get current distribution of emotions in vibe cloud."""
    try:
        if not os.path.exists(VIBE_GRAPH):
            return {"neutral": 1.0}
        
        with open(VIBE_GRAPH, 'r') as f:
            data = json.load(f)
            nodes = data.get('nodes', [])
        
        if not nodes:
            return {"neutral": 1.0}
        
        emotions = {}
        for node in nodes:
            emotion = node.get('emotion', 'neutral')
            emotions[emotion] = emotions.get(emotion, 0) + 1
        
        total = sum(emotions.values())
        for emotion in emotions:
            emotions[emotion] /= total
        
        return emotions
    except Exception as e:
        print(f"Vibe distribution error: {e}")
        return {"neutral": 1.0}

