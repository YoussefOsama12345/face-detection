# Utilities Module

This directory contains utility functions and helper modules for the face detection project.

## 📁 Directory Structure

```
utils/
├── __init__.py           # Package initialization
└── drawing_utils.py      # Drawing and visualization utilities
```

## 🔧 Drawing Utilities

### drawing_utils.py

Contains functions for drawing bounding boxes and annotations on images.

#### Function: `draw_bbox()`

**Purpose**: Draws bounding boxes around detected faces with optional confidence scores.

**Signature**:
```python
def draw_bbox(
    image, 
    bbox, 
    score=None, 
    color=(0, 255, 0), 
    thickness=2
):
```

**Parameters**:
- `image` (numpy.ndarray): Input image in BGR format (OpenCV format)
- `bbox` (dict): Bounding box coordinates in normalized format (0-1)
- `score` (float, optional): Confidence score for the detection
- `color` (tuple, optional): BGR color tuple for the bounding box (default: green)
- `thickness` (int, optional): Line thickness for the bounding box (default: 2)

**Returns**:
- `numpy.ndarray`: Image with bounding box and confidence score drawn

**Bounding Box Format**:
```python
bbox = {
    "xmin": float,    # Normalized x-coordinate (0-1)
    "ymin": float,    # Normalized y-coordinate (0-1)
    "width": float,   # Normalized width (0-1)
    "height": float   # Normalized height (0-1)
}
```

## 🚀 Usage Examples

### Basic Bounding Box Drawing

```python
from src.utils.drawing_utils import draw_bbox
import cv2

# Load image
image = cv2.imread('path/to/image.jpg')

# Define bounding box (normalized coordinates)
bbox = {
    "xmin": 0.2,
    "ymin": 0.1,
    "width": 0.6,
    "height": 0.8
}

# Draw bounding box
result_image = draw_bbox(image, bbox)

# Display result
cv2.imshow('Result', result_image)
cv2.waitKey(0)
```

### Drawing with Confidence Score

```python
# Draw bounding box with confidence score
bbox = {
    "xmin": 0.2,
    "ymin": 0.1,
    "width": 0.6,
    "height": 0.8
}
confidence_score = 0.95

result_image = draw_bbox(
    image, 
    bbox, 
    score=confidence_score,
    color=(0, 255, 0),  # Green color
    thickness=3
)
```

### Custom Styling

```python
# Custom colored bounding box
result_image = draw_bbox(
    image,
    bbox,
    score=0.87,
    color=(255, 0, 0),  # Blue color
    thickness=4
)
```

### Multiple Face Detection Results

```python
# Process multiple detected faces
detected_faces = [
    {"bbox": {"xmin": 0.1, "ymin": 0.1, "width": 0.3, "height": 0.4}, "score": 0.95},
    {"bbox": {"xmin": 0.6, "ymin": 0.2, "width": 0.3, "height": 0.4}, "score": 0.87}
]

for face in detected_faces:
    image = draw_bbox(
        image,
        face["bbox"],
        score=face["score"],
        color=(0, 255, 0)
    )
```

## 🎨 Customization Options

### Color Schemes

```python
# Predefined colors
GREEN = (0, 255, 0)      # Default - high confidence
BLUE = (255, 0, 0)       # Medium confidence
RED = (0, 0, 255)        # Low confidence
YELLOW = (0, 255, 255)   # Warning/attention
WHITE = (255, 255, 255)  # High contrast

# Dynamic color based on confidence
def get_confidence_color(score):
    if score > 0.8:
        return (0, 255, 0)    # Green for high confidence
    elif score > 0.6:
        return (0, 255, 255)  # Yellow for medium confidence
    else:
        return (0, 0, 255)    # Red for low confidence
```

### Line Styles

```python
# Thin lines for subtle detection
result = draw_bbox(image, bbox, thickness=1)

# Thick lines for emphasis
result = draw_bbox(image, bbox, thickness=5)

# Dashed lines (custom implementation)
def draw_dashed_bbox(image, bbox, color=(0, 255, 0)):
    # Custom dashed line implementation
    pass
```

## 🔍 Technical Details

### Coordinate Conversion

The function automatically converts normalized coordinates (0-1) to pixel coordinates:

```python
# Internal conversion process
img_h, img_w, _ = image.shape
x_min = int(bbox['xmin'] * img_w)
y_min = int(bbox['ymin'] * img_h)
width = int(bbox['width'] * img_w)
height = int(bbox['height'] * img_h)
```

### Text Rendering

Confidence scores are displayed as percentages:

```python
if score is not None:
    text = f"{int(score * 100)}%"
    cv2.putText(image, text, (x_min, y_min - 10), 
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, color, 2)
```

### Performance Considerations

- **Efficient Drawing**: Uses OpenCV's optimized drawing functions
- **Memory Management**: Modifies image in-place to minimize memory usage
- **Batch Processing**: Can handle multiple bounding boxes efficiently

## 🐛 Troubleshooting

### Common Issues

1. **Bounding Box Not Visible**:
   - Check if coordinates are in correct range (0-1)
   - Verify image dimensions
   - Ensure color values are in BGR format

2. **Text Overlap**:
   - Adjust text position for multiple detections
   - Use different colors for better visibility

3. **Performance Issues**:
   - Reduce image resolution for faster processing
   - Limit number of simultaneous drawings

### Debug Mode

```python
def debug_draw_bbox(image, bbox, score=None):
    """Debug version with additional information."""
    print(f"Drawing bbox: {bbox}")
    print(f"Image shape: {image.shape}")
    print(f"Score: {score}")
    
    result = draw_bbox(image, bbox, score)
    return result
```

## 📝 API Reference

### draw_bbox Function

```python
def draw_bbox(image, bbox, score=None, color=(0,255,0), thickness=2):
    """
    Draws a bounding box around a detected face on the image.
    
    Args:
        image (numpy.ndarray): Input image in BGR format
        bbox (dict): Normalized bounding box coordinates
        score (float, optional): Confidence score (0-1)
        color (tuple, optional): BGR color tuple
        thickness (int, optional): Line thickness
        
    Returns:
        numpy.ndarray: Image with bounding box drawn
    """
```

## 🔮 Future Enhancements

- Support for different bounding box styles (rounded corners, dashed lines)
- Custom text formatting options
- Animation effects for real-time detection
- Support for additional annotations (landmarks, labels)
- Color-coded confidence levels
- Export options for different formats
