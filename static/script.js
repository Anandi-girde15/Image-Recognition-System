// DOM Elements
const uploadBox = document.querySelector('.upload-box');
const imageInput = document.getElementById('imageInput');
const previewSection = document.getElementById('previewSection');
const previewImage = document.getElementById('previewImage');
const uploadBtn = document.getElementById('uploadBtn');
const resetBtn = document.getElementById('resetBtn');
const resultsSection = document.getElementById('resultsSection');
const loadingSpinner = document.getElementById('loadingSpinner');
const results = document.getElementById('results');
const errorSection = document.getElementById('errorSection');
const errorText = document.getElementById('errorText');
const errorRetryBtn = document.getElementById('errorRetryBtn');

let selectedFile = null;

// Upload box click handler
uploadBox.addEventListener('click', () => {
    imageInput.click();
});

// File input change handler
imageInput.addEventListener('change', (e) => {
    handleFile(e.target.files[0]);
});

// Drag and drop handlers
uploadBox.addEventListener('dragover', (e) => {
    e.preventDefault();
    uploadBox.classList.add('drag-over');
});

uploadBox.addEventListener('dragleave', () => {
    uploadBox.classList.remove('drag-over');
});

uploadBox.addEventListener('drop', (e) => {
    e.preventDefault();
    uploadBox.classList.remove('drag-over');
    const files = e.dataTransfer.files;
    if (files.length > 0) {
        handleFile(files[0]);
    }
});

// Handle file selection
function handleFile(file) {
    if (!file) return;

    // Validate file type
    const validTypes = ['image/png', 'image/jpeg', 'image/gif', 'image/bmp', 'image/webp'];
    if (!validTypes.includes(file.type)) {
        showError('Invalid file type. Please upload an image (PNG, JPG, GIF, BMP).');
        return;
    }

    // Validate file size (16MB)
    if (file.size > 16 * 1024 * 1024) {
        showError('File is too large. Maximum size is 16MB.');
        return;
    }

    selectedFile = file;
    displayPreview(file);
}

// Display image preview
function displayPreview(file) {
    const reader = new FileReader();
    reader.onload = (e) => {
        previewImage.src = e.target.result;
        previewSection.style.display = 'flex';
        resultsSection.style.display = 'none';
        errorSection.style.display = 'none';
    };
    reader.readAsDataURL(file);
}

// Upload and predict
uploadBtn.addEventListener('click', async() => {
    if (!selectedFile) return;

    const formData = new FormData();
    formData.append('image', selectedFile);

    // Show loading state
    resultsSection.style.display = 'flex';
    loadingSpinner.style.display = 'flex';
    results.style.display = 'none';
    errorSection.style.display = 'none';

    try {
        const response = await fetch('/predict', {
            method: 'POST',
            body: formData
        });

        const data = await response.json();

        if (!response.ok) {
            showError(data.error || 'Failed to analyze image.');
            return;
        }

        displayResults(data);
    } catch (error) {
        showError('An error occurred while analyzing the image. Please try again.');
        console.error('Error:', error);
    }
});

// Display prediction results
function displayResults(data) {
    loadingSpinner.style.display = 'none';
    results.style.display = 'block';
    errorSection.style.display = 'none';

    // Display top prediction
    document.getElementById('topClass').textContent = data.top_prediction;
    const topConfidenceBar = document.getElementById('topConfidenceBar');
    topConfidenceBar.style.width = data.top_confidence + '%';
    document.getElementById('topConfidenceText').textContent = data.top_confidence.toFixed(1);

    // Display all predictions
    const predictionsList = document.getElementById('predictionsList');
    predictionsList.innerHTML = '';

    data.predictions.forEach((pred, index) => {
        const item = document.createElement('div');
        item.className = 'prediction-item';
        item.innerHTML = `
            <div class="class-name">${index + 1}. ${pred.class}</div>
            <div class="confidence">${pred.confidence.toFixed(1)}%</div>
        `;
        predictionsList.appendChild(item);
    });

    // Scroll to results
    setTimeout(() => {
        resultsSection.scrollIntoView({ behavior: 'smooth' });
    }, 100);
}

// Show error message
function showError(message) {
    loadingSpinner.style.display = 'none';
    results.style.display = 'none';
    errorSection.style.display = 'flex';
    errorText.textContent = message;
    resultsSection.style.display = 'flex';
}

// Reset and upload another image
resetBtn.addEventListener('click', () => {
    imageInput.value = '';
    selectedFile = null;
    previewSection.style.display = 'none';
    resultsSection.style.display = 'none';
    errorSection.style.display = 'none';
});

// Retry on error
errorRetryBtn.addEventListener('click', () => {
    imageInput.value = '';
    selectedFile = null;
    previewSection.style.display = 'none';
    resultsSection.style.display = 'none';
    errorSection.style.display = 'none';
});