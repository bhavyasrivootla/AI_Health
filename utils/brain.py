import os
import time
import cv2
import numpy as np
import tensorflow as tf
from tensorflow.keras.models import Model

# ================= LOAD MODEL =================
brain_model = tf.keras.models.load_model(
    "models/brain_tumor_cnn.h5",
    compile=False,
)

CLASSES = ["Glioma", "Meningioma", "No Tumor", "Pituitary"]


def _find_last_conv_layer_name(model):
    for layer in reversed(model.layers):
        if isinstance(layer, tf.keras.layers.Conv2D):
            return layer.name
        if hasattr(layer, "layers"):
            nested = _find_last_conv_layer_name(layer)
            if nested:
                return nested
    return None


# ================= GRAD-CAM =================
def generate_gradcam(img_array):
    last_conv_layer = _find_last_conv_layer_name(brain_model)
    if last_conv_layer is None:
        return np.zeros((224, 224), dtype=np.float32)

    grad_model = Model(
        inputs=brain_model.input,
        outputs=[
            brain_model.get_layer(last_conv_layer).output,
            brain_model.output,
        ],
    )

    with tf.GradientTape() as tape:
        conv_outputs, predictions = grad_model(img_array, training=False)
        class_idx = tf.argmax(predictions[0])
        loss = predictions[:, class_idx]

    grads = tape.gradient(loss, conv_outputs)
    if grads is None:
        return np.zeros((224, 224), dtype=np.float32)

    pooled_grads = tf.reduce_mean(grads, axis=(0, 1, 2))

    conv_outputs = conv_outputs[0]
    heatmap = tf.reduce_sum(conv_outputs * pooled_grads, axis=-1)

    heatmap = tf.maximum(heatmap, 0)
    heatmap = heatmap / (tf.reduce_max(heatmap) + 1e-8)
    heatmap = tf.pow(heatmap, 0.5)

    return heatmap.numpy()


# ================= OVERLAY =================
def overlay_heatmap(heatmap, original_img):
    heatmap_resized = cv2.resize(heatmap, (original_img.shape[1], original_img.shape[0]))
    heatmap_uint8 = np.uint8(np.clip(255 * heatmap_resized, 0, 255))
    heatmap_color = cv2.applyColorMap(heatmap_uint8, cv2.COLORMAP_JET)
    return cv2.addWeighted(original_img, 0.6, heatmap_color, 0.4, 0)


# ================= MAIN PREDICT =================
def brain_predict(image_path):
    if not image_path or not os.path.exists(image_path):
        raise ValueError(f"Image file not found at path: {image_path}")

    img = cv2.imread(image_path)
    if img is None:
        raise ValueError(
            f"Unable to read image file at: {image_path}. Please upload a valid JPG or PNG image."
        )

    img = cv2.resize(img, (224, 224))
    img_norm = img.astype("float32") / 255.0
    input_array = np.expand_dims(img_norm, axis=0)

    preds = brain_model.predict(input_array, verbose=0)[0]
    idx = int(np.argmax(preds))

    label = CLASSES[idx]
    confidence = float(preds[idx] * 100)

    heatmap = generate_gradcam(input_array)
    if label == "No Tumor":
        heatmap = np.zeros_like(heatmap)

    gradcam_img = overlay_heatmap(heatmap, img)

    os.makedirs("static/uploads", exist_ok=True)
    heatmap_path = f"static/uploads/gradcam_{time.time()}.jpg"
    cv2.imwrite(heatmap_path, gradcam_img)

    return label, confidence, heatmap_path