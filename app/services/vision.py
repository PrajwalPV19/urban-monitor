import cv2
import os
from ultralytics import YOLO

# Try loading YOLOv8 model, fallback to a placeholder if it fails
try:
    # Use yolov8n as default if specific weights aren't provided
    model = YOLO("yolov8n.pt") 
except Exception as e:
    print(f"Failed to load YOLO model: {e}")
    model = None

def process_image(file_path: str) -> dict:
    """
    Process an image using YOLOv8 to detect urban infrastructure issues.
    Returns a dictionary with detection results.
    """
    if not os.path.exists(file_path):
        return {"error": "File not found"}

    if model is None:
        return {"error": "YOLO model not loaded", "mock_data": True, "detections": ["mock_pothole"]}

    # Perform inference
    results = model(file_path)
    
    detections = []
    # Process results (example logic)
    for result in results:
        boxes = result.boxes
        for box in boxes:
            cls_id = int(box.cls[0])
            conf = float(box.conf[0])
            class_name = model.names[cls_id]
            
            # Filter for specific infrastructure classes (this would depend on custom trained model)
            # For now, just append all detections
            detections.append({
                "class": class_name,
                "confidence": conf,
                "bbox": box.xyxy[0].tolist() # [x1, y1, x2, y2]
            })

    # Save processed image with bounding boxes
    output_path = None
    try:
        # Save to the same path with a prefix
        dir_name = os.path.dirname(file_path)
        base_name = os.path.basename(file_path)
        output_path = os.path.join(dir_name, f"processed_{base_name}")
        
        # results[0].plot() returns BGR numpy array
        processed_img = results[0].plot()
        cv2.imwrite(output_path, processed_img)
        
    except Exception as e:
        print(f"Failed to save processed image: {e}")

    return {
        "status": "success",
        "detections": detections,
        "processed_image_path": output_path
    }
