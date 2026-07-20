# Image Recognition System

A Flask-based web application for image classification that allows users to upload images and receive real-time predictions using AI-powered deep learning models.

## Features

- 🎯 **Real-time Image Classification**: Upload images and get instant predictions
- 🖼️ **Drag & Drop Interface**: Intuitive image upload with drag-and-drop support
- 📊 **Top 5 Predictions**: View confidence scores for the top 5 predictions
- 🎨 **Modern UI**: Responsive design with gradient background and smooth animations
- ⚡ **Fast Processing**: Optimized image preprocessing and prediction pipeline
- 🔒 **Secure File Handling**: Validation of file types and sizes

## Technology Stack

- **Backend**: Python 3.14+, Flask 3.0+
- **AI/ML**: TensorFlow/Keras with MobileNetV2 pre-trained model
- **Image Processing**: OpenCV, NumPy
- **Frontend**: HTML5, CSS3, Vanilla JavaScript
- **File Upload**: Multipart form data with client-side validation

## Project Structure

```
project/
├── app.py                 # Flask application with image classification logic
├── requirements.txt       # Python dependencies
├── static/
│   ├── script.js         # Frontend JavaScript for UI interactions
│   └── style.css         # CSS styling and responsive design
├── templates/
│   └── index.html        # Main web interface
├── uploads/              # Directory for uploaded images
├── tests/
│   └── test_app.py       # Unit tests for endpoints
├── test_basic.py         # Basic Flask endpoint tests
└── test_predict.py       # Prediction endpoint tests
```

## Installation

### Prerequisites
- Python 3.10 or higher
- pip package manager

### Setup Steps

1. **Clone/Navigate to project directory**
   ```bash
   cd project
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **For full ML capabilities (optional)**
   ```bash
   pip install tensorflow
   ```

## Running the Application

### Start the Flask Development Server
```bash
python app.py
```

The application will be available at `http://localhost:5000`

### Using the Web Interface

1. **Home Page**: Navigate to the root URL
2. **Upload Image**: 
   - Click the upload box or drag & drop an image
   - Supported formats: PNG, JPG, JPEG, GIF, BMP
   - Maximum file size: 16MB
3. **View Results**:
   - Top prediction with confidence score
   - Top 5 predictions with individual confidence percentages

## API Endpoints

### `GET /`
Returns the main HTML interface.

### `GET /health`
Health check endpoint.
```json
{
  "status": "ok",
  "model": "MobileNetV2"
}
```

### `POST /predict`
Analyzes an uploaded image and returns predictions.

**Request:**
- Method: POST
- Content-Type: multipart/form-data
- Parameter: `image` (file upload)

**Response:**
```json
{
  "success": true,
  "top_prediction": "Dog",
  "top_confidence": 92.5,
  "predictions": [
    {"class": "Dog", "confidence": 92.5},
    {"class": "Puppy", "confidence": 5.2},
    {"class": "Animal", "confidence": 1.8},
    {"class": "Mammal", "confidence": 0.4},
    {"class": "Pet", "confidence": 0.1}
  ]
}
```

## Testing

### Run Basic Tests
```bash
python test_basic.py
```

### Run Prediction Tests
```bash
python test_predict.py
```

### Run Full Test Suite
```bash
python -m pytest tests/test_app.py -v
```

## Model Information

The system uses **MobileNetV2**, a lightweight yet powerful convolutional neural network:
- Pre-trained on ImageNet dataset (1000 classes)
- Optimized for mobile and edge devices
- Supports real-time inference
- Automatically downloads weights on first use

## Configuration

### File Size Limits
Modify `MAX_CONTENT_LENGTH` in `app.py`:
```python
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB
```

### Allowed File Types
Edit the `ALLOWED_EXTENSIONS` set in `app.py`:
```python
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'bmp'}
```

### Server Configuration
Modify the Flask run parameters in `app.py`:
```python
app.run(debug=True, host='0.0.0.0', port=5000)
```

## Performance Optimization

- **MobileNetV2**: Lightweight model for fast inference
- **Image Resizing**: Images are resized to 224x224 (standard input size)
- **Batch Processing**: Single image inference optimized for latency
- **Lazy Loading**: Model loads on first prediction to save startup time

## Error Handling

The application handles:
- Invalid file types with clear error messages
- Oversized files exceeding 16MB limit
- Image decoding failures
- Model prediction errors with graceful fallbacks

## Deployment

### For Production Use:
1. Install a production WSGI server:
   ```bash
   pip install gunicorn
   ```

2. Run with Gunicorn:
   ```bash
   gunicorn -w 4 -b 0.0.0.0:5000 app:app
   ```

3. Use reverse proxy (Nginx/Apache) for better performance

### Environment Variables
Create a `.env` file for production settings:
```
FLASK_ENV=production
DEBUG=False
MAX_UPLOAD_MB=16
```

## Troubleshooting

### TensorFlow Import Error
If TensorFlow is not installed, the app uses simulated predictions for demo purposes. Install TensorFlow for real predictions:
```bash
pip install tensorflow
```

### Port Already in Use
If port 5000 is occupied, modify the port in `app.py`:
```python
app.run(port=5001)
```

### Image Upload Issues
- Check file is in supported format (PNG, JPG, JPEG, GIF, BMP)
- Verify file size is under 16MB
- Ensure browser has proper file permissions

## Browser Support

- Chrome/Edge 90+
- Firefox 88+
- Safari 14+
- Mobile browsers (iOS Safari, Chrome Mobile)

## Future Enhancements

- [ ] Custom model training interface
- [ ] Batch image processing
- [ ] Real-time webcam predictions
- [ ] Image history and favorites
- [ ] Multi-language support
- [ ] Dark mode theme
- [ ] Export predictions as PDF/CSV
- [ ] REST API for third-party integration

## License

This project is provided as-is for educational and development purposes.

## Support

For issues or questions:
1. Check the troubleshooting section
2. Review error messages in browser console
3. Check Flask server logs in terminal

---

**Version**: 1.0.0  
**Last Updated**: 2026-07-19
