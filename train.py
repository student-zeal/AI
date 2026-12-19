from ultralytics import YOLO
import os

import torch

if __name__ == '__main__':
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    print("Using device:", device)

    # Set the dataset path
    dataset_yaml = r"c:\Users\PRATHAMESH\OneDrive\Desktop\Ai\Dataset\data.yaml"

    # Verify data.yaml exists
    if not os.path.exists(dataset_yaml):
        print(f"Error: data.yaml not found at {dataset_yaml}")
        exit(1)

    print(f"Training YOLO11 on dataset: {dataset_yaml}")

    # Load YOLO11 small model
    model = YOLO('yolo11s.pt')

    # Train the model with comprehensive augmentation
    # Clear GPU cache before training
    torch.cuda.empty_cache()
    
    results = model.train(
        data=dataset_yaml,
        epochs=200,
        imgsz=640,            # 480 Reduced from 640 for RTX 2050 (4GB VRAM)
        batch=4,              # Reduced to 4 because YOLO11s is larger and we need to save VRAM
        
        # ============== COMPREHENSIVE AUGMENTATION ==============
        # Geometric Augmentations
        degrees=25,           # Rotation: ±25 degrees
        translate=0.1,        # Translation (horizontal/vertical shift): ±10%
        scale=0.5,            # Scaling / Zoom (±50% zoom in/out)
        flipud=0.0,           # Vertical flip probability (0 for ID cards)
        fliplr=0.0,           # Horizontal flip probability (0 so we don't mirror ID card text)
        mosaic=1.0,           # Mosaic augmentation: enabled
        
        # Color Augmentations
        hsv_h=0.015,          # HSV hue augmentation: ±1.5%
        hsv_s=0.7,            # HSV saturation augmentation: ±70%
        hsv_v=0.4,            # HSV value (brightness) augmentation: ±40%
        
        # Perspective Augmentation
        perspective=0.0,      # Perspective transform (0 = disabled, use degrees instead)
        
        # Mixup Augmentation
        mixup=0.0,            # Mixup augmentation (mixing images)
        
        # Copy/Paste Augmentation
        copy_paste=0.0,       # Copy-paste augmentation
        
        # =========================================================
        
        device='cuda' if torch.cuda.is_available() else 'cpu',  # Auto-detect device
        # patience=5,           # Early stopping patience
        save=True,
        verbose=True, # False
        
        # Additional training improvements for RTX 2050
        amp=False,            # Disable AMP (can cause VRAM issues on low-end GPUs) True
        cache='disk',         # Cache images on disk for faster loading
        workers=2,            # Reduced workers to save memory # deciable
        # half=False,           # Disable half precision
        # sync_bn=False,        # Disable synchronized batch norm
    )

    print("\n✓ Training completed!")
    print(f"Best model weights saved at: runs/detect/train/weights/best.pt")
