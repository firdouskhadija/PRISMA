from transformers import AutoTokenizer, AutoModelForSequenceClassification
import torch

class FinBERTModel:
    _instance = None
    _model = None
    _tokenizer = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(FinBERTModel, cls).__new__(cls)
            cls._instance._load_model()
        return cls._instance

    def _load_model(self):
        print("Loading FinBERT model... This may take a while first time.")
        try:
            model_name = "ProsusAI/finbert"
            self._tokenizer = AutoTokenizer.from_pretrained(model_name)
            self._model = AutoModelForSequenceClassification.from_pretrained(model_name)
            self._model.eval() # Set to evaluation mode
            print("FinBERT model loaded successfully.")
        except Exception as e:
            print(f"Error loading FinBERT model: {e}")
            self._model = None
            self._tokenizer = None

    @property
    def model(self):
        return self._model

    @property
    def tokenizer(self):
        return self._tokenizer
