import torch
import torch.nn.functional as F

def predict_sentiment(text, model_wrapper):
    """
    Predict sentiment probabilities for a given text.
    Returns a dict with 'positive', 'negative', 'neutral' probabilities.
    """
    model = model_wrapper.model
    tokenizer = model_wrapper.tokenizer

    if not model or not tokenizer:
        print("Model or tokenizer not initialized.")
        return None

    if not text:
        return {'positive': 0.0, 'negative': 0.0, 'neutral': 0.0}

    try:
        inputs = tokenizer(text, return_tensors="pt", padding=True, truncation=True, max_length=512)
        with torch.no_grad():
            outputs = model(**inputs)
        
        # FinBERT output: [positive, negative, neutral] order needs verification for every model, 
        # but ProsusAI/finbert maps: 0: positive, 1: negative, 2: neutral.
        # Wait, let's verify standard FinBERT mapping.
        # Checking HuggingFace model card for ProsusAI/finbert...
        # The model card says the labels are: positive, negative, neutral.
        # Let's double check via config if possible, but assuming this order for now.
        
        predictions = F.softmax(outputs.logits, dim=-1)
        
        # Proper mapping check
        # The config.id2label usually gives the mapping
        id2label = model.config.id2label
        # Expected: {0: 'positive', 1: 'negative', 2: 'neutral'}
        
        probs = predictions[0].tolist()
        
        # Map probabilities dynamically based on id2label if available, otherwise assume standard
        result = {}
        if id2label:
            for idx, label in id2label.items():
                result[label] = probs[idx]
        else:
            # Fallback assumption
            result = {
                'positive': probs[0],
                'negative': probs[1],
                'neutral': probs[2]
            }
            
        return result

    except Exception as e:
        print(f"Error during inference: {e}")
        return None
