# Face Detection Project

A Python-based face detection application that uses MediaPipe and OpenCV to detect faces in images and videos. This project provides a simple yet powerful interface for face detection with bounding box visualization and confidence scores.

## 🚀 Features

- **Face Detection**: Detect multiple faces in images using MediaPipe's advanced face detection model
- **Real-time Processing**: Process images and videos with high accuracy
- **Visualization**: Draw bounding boxes around detected faces with confidence scores
- **Flexible Input**: Support for various image formats (JPEG, PNG, etc.)
- **Output Generation**: Save processed images with face detection results
- **Interactive Interface**: User-friendly command-line interface

## 📋 Prerequisites

- Python 3.8 or higher
- OpenCV
- MediaPipe
- NumPy

## 🛠️ Installation

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd face_detection
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Verify installation**:
   ```bash
   python main.py
   ```

## 📁 Project Structure

```
face_detection/
├── data/
│   ├── images/          # Input images for face detection
│   └── videos/          # Input videos for face detection
├── outputs/
│   ├── images/          # Processed images with face detection
│   └── videos/          # Processed videos with face detection
├── src/
│   ├── config.py        # Configuration settings
│   ├── detectors/
│   │   ├── __init__.py
│   │   └── face_detector.py  # Main face detection logic
│   └── utils/
│       ├── __init__.py
│       └── drawing_utils.py   # Drawing utilities for visualization
├── main.py              # Main application entry point
├── requirements.txt     # Python dependencies
└── README.md           # This file
```

## 🎯 Usage

### Basic Usage

1. **Run the application**:
   ```bash
   python main.py
   ```

2. **Enter the image path** when prompted:
   ```
   Enter the image path: data/images/messi.jpeg
   ```

3. **View results**:
   - The application will display the image with detected faces
   - Press any key to close the display window
   - Processed images are saved in the `outputs/images/` directory

### Example Output

```
Loading image...
Enter the image path: data/images/messi.jpeg
Image loaded successfully. Shape: (256, 197, 3)
Initializing face detector...
Detecting faces...
Face detection completed. Found 1 faces.
Displaying image...
Output image saved to: outputs/images/output_messi.jpeg
Face 1: BBox={'xmin': 0.2, 'ymin': 0.1, 'width': 0.6, 'height': 0.8}, Confidence=0.95
```

## ⚙️ Configuration

The project uses a configuration file (`src/config.py`) with the following settings:

- `MIN_DETECTION_CONFIDENCE`: Minimum confidence threshold for face detection (default: 0.5)
- `MODEL_SELECTION`: MediaPipe model selection (0 for short-range, 1 for full-range)
- `DATA_RAW_DIR`: Directory for raw input data
- `OUTPUT_IMAGES_DIR`: Directory for processed image outputs

## 🔧 Customization

### Adjusting Detection Sensitivity

Modify the confidence threshold in `src/config.py`:

```python
MIN_DETECTION_CONFIDENCE = 0.7  # Higher value = more strict detection
```

### Using Different Models

Change the model selection in `src/config.py`:

```python
MODEL_SELECTION = 1  # 0 for short-range, 1 for full-range detection
```

## 📊 Performance

- **Accuracy**: High accuracy face detection using MediaPipe's state-of-the-art models
- **Speed**: Optimized for real-time processing
- **Memory**: Efficient memory usage with optimized image processing

## 🐛 Troubleshooting

### Common Issues

1. **MediaPipe Installation Error**:
   ```bash
   pip install mediapipe --upgrade
   ```

2. **OpenCV Display Issues**:
   - Ensure you have a display environment (for GUI applications)
   - On headless servers, the application will save images without display

3. **Image Loading Errors**:
   - Verify the image path is correct
   - Ensure the image format is supported (JPEG, PNG, etc.)

### Debug Mode

The application includes debug information to help identify issues:
- Image loading status
- Face detection progress
- Processing results

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- [MediaPipe](https://mediapipe.dev/) for the face detection models
- [OpenCV](https://opencv.org/) for computer vision utilities
- [NumPy](https://numpy.org/) for numerical computing

## 📞 Support

If you encounter any issues or have questions:

1. Check the [troubleshooting](#troubleshooting) section
2. Review the project documentation
3. Open an issue on the project repository

---

**Happy Face Detecting! 🎉**
