import json
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parent / "ai_platforms.json"


class DataManager:
    @staticmethod
    def load():
        if not DATA_FILE.exists():
            sample = [
                {
                    "name": "ChatGPT",
                    "usage": "متن و چت",
                    "url": "https://chat.openai.com",
                    "category": "LLM"
                },
                {
                    "name": "Midjourney",
                    "usage": "تولید تصویر",
                    "url": "https://midjourney.com",
                    "category": "Image"
                }
            ]
            DataManager.save(sample)
            return sample

        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)

    @staticmethod
    def save(data_list):
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump(data_list, f, ensure_ascii=False, indent=2)
