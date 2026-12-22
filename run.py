import tensorflow as tf
from tensorflow.keras.models import load_model as original_load_model
import builtins

print("Loading brain tumor model...")

# Load main brain model
builtins.model = original_load_model(
    "models/brain_tumor_cnn.h5",
    compile=False
)

print("✅ Brain model loaded")

# 🔥 PATCH loader
def patched_load_model(path, *args, **kwargs):
    print(f"🔧 Loading model: {path}")

    # ❌ SKIP chest model completely
    if "chest_classifier" in path:
        print("⚠️ Skipping incompatible chest model")
        return None

    return original_load_model(path, compile=False)

# Apply patch
tf.keras.models.load_model = patched_load_model

print("✅ Patched TensorFlow loader")

# Run app
import app