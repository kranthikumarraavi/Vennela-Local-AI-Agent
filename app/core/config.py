import json
from pathlib import Path

class Config:
    def __init__(self):

        base_path=Path(__file__).parent.parent / "personality"

        self.personality=self._load_json(
            base_path/"personality.json"

        )
        self.owner=self._load_json(
            base_path/"owner.json"
        )

    def _load_json(self,file_path):
        with open(file_path,"r",encoding="utf-8") as file:
            return json.load(file)
    def get_personality(self,key,default=None):
        return self.personality.get(key,default)
    def get_owner(self,key,default=None):
        return self.owner.get(key,default)
    