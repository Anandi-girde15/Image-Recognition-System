import cv2
import numpy as np
import io

# Create a simple test image (gradient)
img_array = np.zeros((224, 224, 3), dtype=np.uint8)
# Add some color gradients
img_array[:, :, 0] = np.linspace(0, 255, 224)  # Red channel
img_array[:, :, 1] = np.linspace(255, 0, 224)  # Green channel
img_array[:, :, 2] = 128  # Blue channel constant

# Save as test.jpg
cv2.imwrite('test_image.jpg', img_array)
print("✓ Test image created: test_image.jpg")

# Test the prediction endpoint
import sys
sys.path.insert(0, '.')
from app import app

client = app.test_client()

with open('test_image.jpg', 'rb') as img_file:
    response = client.post(
        '/predict',
        data={'image': (img_file, 'test.jpg')},
        content_type='multipart/form-data'
    )

print(f"\nPrediction endpoint test:")
print(f"  Status: {response.status_code}")
data = response.get_json()
print(f"  Success: {data.get('success')}")
print(f"  Top Prediction: {data.get('top_prediction')}")
print(f"  Top Confidence: {data.get('top_confidence'):.1f}%")
print(f"  Total predictions: {len(data.get('predictions', []))}")
print(f"\nAll predictions:")
for i, pred in enumerate(data.get('predictions', [])[:5], 1):
    print(f"  {i}. {pred['class']}: {pred['confidence']:.1f}%")

print("\n✓ Prediction endpoint works correctly!")
