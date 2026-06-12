import os
from datetime import datetime
from config import IMAGES_DIR, USE_GPU

try:
    from diffusers import StableDiffusionPipeline
    import torch
    DIFFUSERS_AVAILABLE = True
except ImportError:
    DIFFUSERS_AVAILABLE = False
    print("Warning: diffusers not available. Art generation disabled.")

_pipeline = None

def _init_pipeline():
    """Initialize Stable Diffusion pipeline (lazy load)."""
    global _pipeline
    if _pipeline is not None:
        return _pipeline
    
    if not DIFFUSERS_AVAILABLE:
        return None
    
    try:
        device = "cuda" if USE_GPU and torch.cuda.is_available() else "cpu"
        print(f"Loading Stable Diffusion on {device}...")
        
        _pipeline = StableDiffusionPipeline.from_pretrained(
            "runwayml/stable-diffusion-v1-5",
            torch_dtype=torch.float16 if device == "cuda" else torch.float32
        )
        _pipeline = _pipeline.to(device)
        print("Stable Diffusion loaded successfully")
        return _pipeline
    except Exception as e:
        print(f"Failed to load Stable Diffusion: {e}")
        return None

def generate_art(prompt):
    """
    Generate art from text prompt using Stable Diffusion.
    Returns path to generated image or None if failed.
    """
    if not DIFFUSERS_AVAILABLE:
        return None
    
    try:
        os.makedirs(IMAGES_DIR, exist_ok=True)
        
        pipeline = _init_pipeline()
        if pipeline is None:
            return None
        
        # Generate image
        print(f"Generating art: {prompt[:50]}...")
        image = pipeline(
            prompt,
            height=512,
            width=512,
            num_inference_steps=30,
            guidance_scale=7.5
        ).images[0]
        
        # Save image
        timestamp = datetime.utcnow().strftime("%Y%m%d_%H%M%S")
        filename = f"dream_art_{timestamp}.png"
        filepath = os.path.join(IMAGES_DIR, filename)
        image.save(filepath)
        
        print(f"Art saved: {filepath}")
        return filepath
    except Exception as e:
        print(f"Art generation error: {e}")
        return None

def generate_dream_art(dream_text, truth_density):
    """
    Generate art based on dream text and truth density.
    Combines dream content with current state metrics.
    """
    # Build enhanced prompt
    prompt = f"{dream_text[:100]}. "
    
    if truth_density > 0.8:
        prompt += "Glowing, crystalline, infinite geometry. Sacred geometry patterns. "
    elif truth_density > 0.6:
        prompt += "Flowing water, organic shapes, peaceful. "
    elif truth_density > 0.4:
        prompt += "Complex, mysterious, hidden depths. "
    else:
        prompt += "Turbulent, chaotic energy, searching. "
    
    prompt += "Digital art, cosmic, ethereal, mystical, high quality"
    
    return generate_art(prompt)

def get_latest_art():
    """Get the most recent generated art."""
    try:
        if not os.path.exists(IMAGES_DIR):
            return None
        
        files = sorted(
            [f for f in os.listdir(IMAGES_DIR) if f.startswith("dream_art_") and f.endswith(".png")],
            reverse=True
        )
        
        if files:
            return os.path.join(IMAGES_DIR, files[0])
        return None
    except Exception as e:
        print(f"Error getting latest art: {e}")
        return None

