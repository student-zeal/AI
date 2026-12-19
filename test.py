from ultralytics import YOLO
import os
from pathlib import Path
import cv2
import torch

if __name__ == '__main__':
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    print("Using device:", device)

    # Create output folder for detected images
    output_dir = r"c:\Users\PRATHAMESH\OneDrive\Desktop\Ai\detected_images"
    os.makedirs(output_dir, exist_ok=True)
    print(f"✓ Output folder created at: {output_dir}")

    # Load the trained model
    model_path = r"C:\Users\PRATHAMESH\OneDrive\Desktop\Ai\runs\detect\train-2\weights\best.pt"
    
    if not os.path.exists(model_path):
        print(f"Error: Model not found at {model_path}")
        print("Please ensure training is completed first.")
        exit(1)

    print(f"\n✓ Loading trained model from: {model_path}")
    model = YOLO(model_path)

    # Path to test images
    test_images_dir = r"C:\Users\PRATHAMESH\OneDrive\Desktop\Ai\Dataset\test\images"

    if not os.path.exists(test_images_dir):
        print(f"Error: Test images directory not found at {test_images_dir}")
        exit(1)

    # Get all image files
    image_extensions = ['.jpg', '.jpeg', '.png', '.bmp']
    image_files = [f for f in os.listdir(test_images_dir) 
                   if os.path.splitext(f)[1].lower() in image_extensions]

    if not image_files:
        print(f"Error: No images found in {test_images_dir}")
        exit(1)

    print(f"\n✓ Found {len(image_files)} test images")
    print("=" * 60)
    print("Running inference on test images...")
    print("=" * 60)

    total_detections = 0
    detection_count = 0

    # Run inference on each test image
    for i, image_file in enumerate(image_files, 1):
        image_path = os.path.join(test_images_dir, image_file)

        # Run inference
        results = model(image_path, conf=0.25)  # conf=0.25 is confidence threshold

        # Process results
        for result in results:
            # Get annotated image with bounding boxes
            annotated_img = result.plot()
            
            # Save the annotated image
            output_filename = f"detected_{image_file}"
            output_path = os.path.join(output_dir, output_filename)
            cv2.imwrite(output_path, annotated_img)


            # Count detections
            num_detections = len(result.boxes)
            total_detections += num_detections
            if num_detections > 0:
                detection_count += 1
            
            # Print progress
            print(f"[{i}/{len(image_files)}] {image_file}")
            if num_detections > 0:
                print(f"   └─ Detections: {num_detections}")
                for box in result.boxes:
                    conf = box.conf[0].item()
                    cls_id = int(box.cls[0].item())
                    cls_name = model.names[cls_id]
                    print(f"      • {cls_name}: {conf:.2%}")

    print("\n" + "=" * 60)
    print("TESTING SUMMARY")
    print("=" * 60)
    print(f"Total test images: {len(image_files)}")
    print(f"Images with detections: {detection_count}")
    print(f"Total detections: {total_detections}")
    if len(image_files) > 0:
        avg_detections = total_detections / len(image_files)
        print(f"Average detections per image: {avg_detections:.2f}")
    print(f"\n✓ All detected images saved to: {output_dir}")
    print("\nYou can now view the results in the 'detected_images' folder!")
