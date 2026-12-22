import cv2
import numpy as np
import tensorflow as tf
import time
from tensorflow.keras.models import Model

# ================= LOAD MODELS =================
classifier = tf.keras.models.load_model(
    "models/chest_classifier_densenet.h5",
    compile=False
)

segmenter = tf.keras.models.load_model(
    "models/chest_segmentation_unet.h5",
    compile=False
)

CLASSES = ["COVID", "Lung_Opacity", "Normal", "Viral Pneumonia"]

# ================= GRAD-CAM =================
def generate_gradcam(img_array):

    last_conv_layer = None
    for layer in reversed(classifier.layers):
        if isinstance(layer, tf.keras.layers.Conv2D):
            last_conv_layer = layer.name
            break

    grad_model = Model(
        inputs=classifier.input,
        outputs=[
            classifier.get_layer(last_conv_layer).output,
            classifier.output
        ]
    )

    with tf.GradientTape() as tape:
        conv_outputs, predictions = grad_model(img_array)
        class_idx = tf.argmax(predictions[0])
        loss = predictions[:, class_idx]

    grads = tape.gradient(loss, conv_outputs)
    pooled_grads = tf.reduce_mean(grads, axis=(0,1,2))

    conv_outputs = conv_outputs[0]
    heatmap = tf.reduce_sum(conv_outputs * pooled_grads, axis=-1)

    heatmap = tf.maximum(heatmap, 0)
    heatmap /= tf.reduce_max(heatmap) + 1e-8

    return heatmap.numpy()

# ================= OVERLAY =================
def overlay_heatmap(heatmap, image):

    heatmap = cv2.resize(heatmap,(224,224))
    heatmap = np.uint8(255 * heatmap)
    heatmap = cv2.applyColorMap(heatmap, cv2.COLORMAP_JET)

    image = np.uint8(image * 255)

    return cv2.addWeighted(image, 0.6, heatmap, 0.4, 0)

# ================= MAIN FUNCTION =================
def chest_predict(image_path):

    img = cv2.imread(image_path)
    img = cv2.resize(img,(224,224))
    img_norm = img.astype("float32")/255.0

    input_array = np.expand_dims(img_norm, axis=0)

    # ================= CLASSIFICATION =================
    preds = classifier.predict(input_array)[0]
    idx = np.argmax(preds)

    label = CLASSES[idx]
    confidence = float(preds[idx]*100)

    # ================= GRAD-CAM =================
    heatmap = generate_gradcam(input_array)
    gradcam_img = overlay_heatmap(heatmap, img_norm)

    gradcam_path = f"static/uploads/gradcam_{time.time()}.jpg"
    cv2.imwrite(gradcam_path, gradcam_img)

    # ================= SEGMENTATION =================
    infection_percent = "0%"
    severity = "Healthy"
    seg_path = None

    if label != "Normal":

        mask = segmenter.predict(input_array)[0]
        mask = cv2.resize(mask,(224,224))

        mask_binary = (mask > 0.5).astype(np.uint8)

        infected_pixels = np.sum(mask_binary)
        total_pixels = mask_binary.size

        percent = (infected_pixels / total_pixels) * 100
        infection_percent = f"{percent:.2f}%"

        # severity logic
        if percent > 25:
            severity = "Severe"
        elif percent > 10:
            severity = "Moderate"
        else:
            severity = "Mild"

        # overlay segmentation
        mask_vis = (mask_binary * 255).astype(np.uint8)
        mask_colored = cv2.applyColorMap(mask_vis, cv2.COLORMAP_JET)

        overlay = cv2.addWeighted(img, 0.7, mask_colored, 0.3, 0)

        seg_path = f"static/uploads/seg_{time.time()}.jpg"
        cv2.imwrite(seg_path, overlay)

    return (
        label,
        confidence,
        infection_percent,
        severity,
        gradcam_path,
        seg_path
    )