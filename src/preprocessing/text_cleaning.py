import re

def clean_text(text):
    """
    Perform minimal text cleaning for FinBERT.
    - Removes HTML tags.
    - Removes excessive whitespace.
    - Keeps punctuation as it's important for BERT context.
    """
    if not text:
        return ""
    
    # Remove HTML tags
    text = re.sub(r'<.*?>', '', text)
    
    # Remove excessive newlines and spaces
    text = re.sub(r'\s+', ' ', text).strip()
    
    return text
