from llama_cpp import Llama
import os

from app.core.config import Config

class ModelLoader:
    def __init__(self):
        self.model=None
        self.config=Config()
    def load(self,model_path):
        ai_name=self.config.get_personality("name")
        model_name=self.config.get_personality("model")
        print("="*60)
        print(f"Loading {ai_name} Brain...")
        print(f"Model: {model_name}")
        print('='*60)
        self.model=Llama(
            model_path=model_path,
            n_ctx=4096,
            n_threads=os.cpu_count(),
            n_gpu_layers=0,
            verbose=False

        )
        print(f"{ai_name} Brain Loaded Successfully")
    def get_model(self):
        return self.model