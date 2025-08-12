import cv2


def draw_bbox(image, bbox, score=None, color=(0,255,0), thickness=2):
    """
    Draws a bounding box around a detected face on the image, optionally adding the confidence score.

    Args:
        image (numpy.ndarray): The input image in BGR format (as used by OpenCV).
        bbox (dict): A dictionary containing normalized bounding box coordinates with keys:
                     'xmin', 'ymin', 'width', 'height' (all values between 0 and 1).
        score (float, optional): Confidence score for the detection (between 0 and 1).
        color (tuple, optional): Color of the bounding box in BGR format. Default is green (0, 255, 0).
        thickness (int, optional): Thickness of the bounding box lines. Default is 2.

    Returns:
        numpy.ndarray: The image with the bounding box (and confidence score) drawn on it.
    """
     
    img_h,img_w,_ = image.shape

    x_min = int(bbox['xmin'] * img_w)
    y_min = int(bbox['ymin'] * img_h)
    width = int(bbox['width'] * img_w)
    height = int(bbox['height'] * img_h)     

    cv2.rectangle(image, (x_min, y_min), (x_min + width, y_min + height), color, thickness)

    if score is not None:
        text = f"{int(score * 100)}%"
        cv2.putText(image, text, (x_min, y_min - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.6, color, 2)

    return image

    