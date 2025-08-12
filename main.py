
import cv2
from src.detectors.face_detector import FaceDetector
import os

def main():
    print("Loading image...")
    image_path = input("Enter the image path: ")
    
    filename = image_path.split("\\")[-1]
    
    image = cv2.imread(image_path)
    
    if image is None:
        print("Error: Could not load image from the specified path")
        print("Please check if the file exists and the path is correct.")
        return
    
    print(f"Image loaded successfully. Shape: {image.shape}")

    print("Initializing face detector...")
    detector = FaceDetector()
    
    print("Detecting faces...")
    processed_image, faces = detector.detect_faces(image)
    
    print(f"Face detection completed. Found {len(faces)} faces.")

    print("Displaying image...")
    print(f"Processed image shape: {processed_image.shape}")
    print(f"Processed image dtype: {processed_image.dtype}")

    output_dir = 'outputs/images'
    os.makedirs(output_dir, exist_ok=True)

    output_path = os.path.join(output_dir, f'output_{filename}')
    cv2.imwrite(output_path, processed_image)
    print(f"Output image saved to: {output_path}")
    
    try:
        cv2.imshow('Face Detection', processed_image)
        print("Image window created successfully")
        print("Press any key to close the window...")
        cv2.waitKey(0)
        cv2.destroyAllWindows()
        print("Window closed")
    except Exception as e:
        print(f"Error displaying image: {e}")
        
        output_dir = 'outputs/images'
        os.makedirs(output_dir, exist_ok=True)
        output_path = os.path.join(output_dir, f'output_{filename}')
        cv2.imwrite(output_path, processed_image)
        print(f"Image saved to: {output_path}")
        return

    
    for i, face in enumerate(faces):
        print(f"Face {i+1}: BBox={face['bbox']}, Confidence={face['score']:.2f}")

if __name__ == "__main__":
    main()