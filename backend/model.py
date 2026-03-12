"""
model.py — Loads the trained Keras model and runs predictions.
"""

import json
import numpy as np
from pathlib import Path
import tensorflow as tf

# ── Paths ──────────────────────────────────────────────
BASE_DIR       = Path(__file__).parent
MODEL_PATH     = BASE_DIR / "snake_best_v2.keras"
LABEL_MAP_PATH = BASE_DIR / "label_map.json"

# ── Image config (must match training) ─────────────────
IMG_SIZE = (260, 260)


class SnakeClassifier:
    def __init__(self):
        print("🔄 Loading model...")
        self.model      = tf.keras.models.load_model(str(MODEL_PATH))
        self.label_map  = self._load_label_map()
        self.class_names = sorted(self.label_map.keys())  # alphabetical — same as Keras training
        print(f"✅ Model loaded — {len(self.class_names)} classes")

    def _load_label_map(self) -> dict:
        with open(LABEL_MAP_PATH) as f:
            return json.load(f)

    def predict(self, image_bytes: bytes, top_k: int = 3) -> dict:
        """
        Takes raw image bytes, returns top-k predictions.
        """
        # Decode & preprocess image
        img = tf.image.decode_image(image_bytes, channels=3, expand_animations=False)
        img = tf.image.resize(img, IMG_SIZE)
        img = tf.expand_dims(img, axis=0)           # add batch dimension
        img = tf.cast(img, tf.float32)

        # Run inference
        preds      = self.model.predict(img, verbose=0)[0]
        top_k_idx  = np.argsort(preds)[::-1][:top_k]

        results = []
        for idx in top_k_idx:
            name     = self.class_names[idx]
            info     = self.label_map.get(name, {})
            results.append({
                "rank":        len(results) + 1,
                "class_name":  name,
                "binomial":    info.get("binomial", name.replace("_", " ")),
                "common_name": info.get("common_name", "Unknown"),
                "poisonous":   info.get("poisonous", False),
                "confidence":  round(float(preds[idx]) * 100, 2),
            })

        return {
            "top_prediction": results[0],
            "all_predictions": results,
        }


# Singleton — loaded once when server starts
classifier = SnakeClassifier()