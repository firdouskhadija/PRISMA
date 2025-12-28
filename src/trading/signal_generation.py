def generate_signal(sentiment_probs):
    """
    Generate trading signal based on sentiment probabilities.
    Rules:
    - BUY if P_pos > 0.6
    - SELL if P_neg > 0.6
    - HOLD otherwise
    
    Args:
        sentiment_probs (dict): Dictionary with keys 'positive', 'negative', 'neutral'
                                and values as floats.
    
    Returns:
        str: 'BUY', 'SELL', or 'HOLD'
    """
    if not sentiment_probs:
        return 'HOLD'
    
    p_pos = sentiment_probs.get('positive', 0.0)
    p_neg = sentiment_probs.get('negative', 0.0)
    
    if p_pos > 0.6:
        return 'BUY'
    elif p_neg > 0.6:
        return 'SELL'
    else:
        return 'HOLD'
