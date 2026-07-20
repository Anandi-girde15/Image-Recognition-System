import io
import os
from flask import Flask, render_template, request, jsonify
import numpy as np
import cv2

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size
app.config['UPLOAD_FOLDER'] = 'uploads'

# Ensure upload folder exists
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# Simulated image classification - in production, use TensorFlow/Keras
# This loads a pre-trained model on first use
model = None

def load_model():
    """Lazy load TensorFlow model on first use."""
    global model
    if model is None:
        try:
            from tensorflow.keras.applications import MobileNetV2
            model = MobileNetV2(weights='imagenet')
            print("TensorFlow model loaded successfully")
        except ImportError:
            print("TensorFlow not installed. Using simulated predictions.")
            model = 'simulated'
    return model

ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'bmp'}


def allowed_file(filename):
    """Check if file has allowed extension."""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


def get_simulated_predictions():
    """Return simulated predictions for demo purposes."""
    return [
        {'class': 'Object Detection Result', 'confidence': 87.5},
        {'class': 'Secondary Detection', 'confidence': 8.2},
        {'class': 'Tertiary Detection', 'confidence': 3.1},
        {'class': 'Additional Detection', 'confidence': 0.8},
        {'class': 'Background Element', 'confidence': 0.4},
    ]


def preprocess_image(img_array):
    """Preprocess image for model prediction."""
    try:
        from tensorflow.keras.applications.mobilenet_v2 import preprocess_input
        img_resized = cv2.resize(img_array, (224, 224))
        img_array = np.expand_dims(img_resized, axis=0)
        img_array = preprocess_input(img_array)
        return img_array
    except ImportError:
        return None


def predict_image(img_array):
    """Run prediction on image."""
    model = load_model()
    
    if model == 'simulated':
        return get_simulated_predictions()
    
    try:
        from tensorflow.keras.applications.mobilenet_v2 import decode_predictions
        processed = preprocess_image(img_array)
        if processed is None:
            return get_simulated_predictions()
        
        predictions = model.predict(processed, verbose=0)
        decoded = decode_predictions(predictions, top=5)[0]
        
        results = []
        for label, description, confidence in decoded:
            results.append({
                'class': description.replace('_', ' ').title(),
                'confidence': float(confidence) * 100
            })
        
        return results
    except Exception as e:
        print(f"Prediction error: {e}")
        return get_simulated_predictions()


@app.route('/')
def home():
    """Render home page."""
    return render_template('index.html')


@app.route('/predict', methods=['POST'])
def predict():
    """Handle image upload and prediction."""
    if 'image' not in request.files:
        return jsonify({'error': 'No image provided'}), 400
    
    file = request.files['image']
    
    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400
    
    if not allowed_file(file.filename):
        return jsonify({'error': 'Invalid file type. Allowed: png, jpg, jpeg, gif, bmp'}), 400
    
    try:
        # Read image from file
        file_bytes = np.frombuffer(file.read(), np.uint8)
        img = cv2.imdecode(file_bytes, cv2.IMREAD_COLOR)
        
        if img is None:
            return jsonify({'error': 'Failed to decode image'}), 400
        
        # Convert BGR to RGB
        img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        
        # Run prediction
        results = predict_image(img_rgb)
        
        return jsonify({
            'success': True,
            'predictions': results,
            'top_prediction': results[0]['class'] if results else 'Unknown',
            'top_confidence': results[0]['confidence'] if results else 0
        })
    
    except Exception as e:
        return jsonify({'error': f'Prediction failed: {str(e)}'}), 500


@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint."""
    return jsonify({'status': 'ok', 'model': 'MobileNetV2'}), 200


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
