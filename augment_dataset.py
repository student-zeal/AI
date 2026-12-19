"""
Comprehensive Data Augmentation for Aadhar Card Detection
Applies multiple augmentation techniques to create synthetic variations
"""

import albumentations as A
import cv2
import os
from pathlib import Path
import json
from tqdm import tqdm
import shutil

def create_augmentation_pipeline():
    """Create comprehensive augmentation pipeline for Aadhar cards"""
    return A.Compose([
        # Geometric Transformations
        A.Rotate(limit=25, p=0.8, border_mode=cv2.BORDER_CONSTANT),  # Rotations (document at angles)
        A.Perspective(scale=(0.05, 0.1), p=0.5),  # Perspective distortion (card at angles)
        A.ShiftScaleRotate(shift_limit=0.1, scale_limit=0.2, rotate_limit=15, p=0.7),  # Combined shift/scale/rotate
        
        # Optical Distortions
        A.GaussNoise(p=0.3),  # Gaussian noise (low quality scans)
        A.GlassBlur(p=0.2),  # Glass-like blur effect
        A.MotionBlur(blur_limit=5, p=0.3),  # Motion blur (camera movement)
        A.Blur(blur_limit=3, p=0.3),  # Standard blur (out of focus)
        
        # Brightness & Contrast
        A.RandomBrightnessContrast(brightness_limit=0.3, contrast_limit=0.3, p=0.8),  # Lighting variations
        A.RandomGamma(p=0.3),  # Gamma correction (different exposure)
        A.CLAHE(p=0.3),  # Contrast Limited Adaptive Histogram Equalization
        
        # Color Transformations
        A.HueSaturationValue(hue_shift_limit=20, sat_shift_limit=30, val_shift_limit=20, p=0.7),  # Color variations
        A.ColorJitter(brightness=0.2, contrast=0.2, saturation=0.2, hue=0.1, p=0.5),  # Color jittering
        A.RandomRain(p=0.1),  # Rain effect
        A.RandomSunFlare(p=0.1),  # Sun glare/flare
        
        # Spatial Transformations
        A.Affine(scale=(0.85, 1.15), p=0.5),  # Scaling (cards at different distances)
        A.ElasticTransform(p=0.1),  # Elastic deformations
        A.GridDistortion(p=0.1),  # Grid-based distortion
        
        # Weather Effects
        A.RandomFog(p=0.1),  # Fog/haze effect
        
        # Channel-based
        A.CoarseDropout(max_holes=8, max_height=20, max_width=20, min_holes=4, p=0.2),  # Random occlusion
        
    ], bbox_params=A.BboxParams(format='pascal_voc', min_visibility=0.3))

def load_bboxes_from_txt(bbox_file):
    """Load bboxes from YOLO format txt file and convert to pascal_voc"""
    bboxes = []
    if not os.path.exists(bbox_file):
        return bboxes
    
    with open(bbox_file, 'r') as f:
        for line in f.readlines():
            parts = line.strip().split()
            if len(parts) >= 5:
                class_id = int(parts[0])
                # YOLO format: class x_center y_center width height (normalized)
                x_center, y_center, width, height = map(float, parts[1:5])
                
                # For now, we'll note these - conversion happens with image dimensions
                bboxes.append({
                    'class_id': class_id,
                    'x_center': x_center,
                    'y_center': y_center,
                    'width': width,
                    'height': height
                })
    
    return bboxes

def convert_yolo_to_pascal_voc(bbox, img_height, img_width):
    """Convert YOLO format (normalized) to Pascal VOC format (pixel coords)"""
    x_center = bbox['x_center'] * img_width
    y_center = bbox['y_center'] * img_height
    width = bbox['width'] * img_width
    height = bbox['height'] * img_height
    
    x_min = max(0, x_center - width / 2)
    y_min = max(0, y_center - height / 2)
    x_max = min(img_width, x_center + width / 2)
    y_max = min(img_height, y_center + height / 2)
    
    return [x_min, y_min, x_max, y_max, bbox['class_id']]

def convert_pascal_voc_to_yolo(bbox_pascal, img_height, img_width):
    """Convert Pascal VOC format back to YOLO format"""
    x_min, y_min, x_max, y_max, class_id = bbox_pascal
    
    x_center = (x_min + x_max) / 2 / img_width
    y_center = (y_min + y_max) / 2 / img_height
    width = (x_max - x_min) / img_width
    height = (y_max - y_min) / img_height
    
    return f"{int(class_id)} {x_center} {y_center} {width} {height}"

def augment_dataset(dataset_root, output_root, augmentations_per_image=3):
    """
    Apply augmentations to entire dataset while preserving annotation format
    
   5 Args:
        dataset_root: Root directory containing train/valid/test splits
        output_root: Output directory for augmented dataset
        augmentations_per_image: Number of augmented versions per image
    """
    
    augmentation_pipeline = create_augmentation_pipeline()
    splits = ['train', 'valid', 'test']
    
    for split in splits:
        split_images_dir = os.path.join(dataset_root, split, 'images')
        split_labels_dir = os.path.join(dataset_root, split, 'labels')
        
        if not os.path.exists(split_images_dir):
            print(f"⚠️  Skipping {split} - directory not found")
            continue
        
        output_images_dir = os.path.join(output_root, split, 'images')
        output_labels_dir = os.path.join(output_root, split, 'labels')
        
        os.makedirs(output_images_dir, exist_ok=True)
        os.makedirs(output_labels_dir, exist_ok=True)
        
        image_files = [f for f in os.listdir(split_images_dir) 
                      if f.lower().endswith(('.jpg', '.jpeg', '.png'))]
        
        print(f"\n{'='*60}")
        print(f"Augmenting {split.upper()} split ({len(image_files)} images)")
        print(f"{'='*60}")
        
        for img_file in tqdm(image_files, desc=f"Processing {split}"):
            img_path = os.path.join(split_images_dir, img_file)
            label_file = os.path.splitext(img_file)[0] + '.txt'
            label_path = os.path.join(split_labels_dir, label_file)
            
            # Read image
            image = cv2.imread(img_path)
            if image is None:
                print(f"⚠️  Failed to read image: {img_file}")
                continue
            
            image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
            img_height, img_width = image.shape[:2]
            
            # Load bboxes
            yolo_bboxes = load_bboxes_from_txt(label_path)
            bboxes_pascal = [convert_yolo_to_pascal_voc(bbox, img_height, img_width) 
                           for bbox in yolo_bboxes]
            
            # Save original image
            output_img_path = os.path.join(output_images_dir, img_file)
            cv2.imwrite(output_img_path, cv2.cvtColor(image, cv2.COLOR_RGB2BGR))
            
            # Save original labels
            if bboxes_pascal:
                output_label_path = os.path.join(output_labels_dir, label_file)
                with open(output_label_path, 'w') as f:
                    for bbox_pascal in bboxes_pascal:
                        yolo_line = convert_pascal_voc_to_yolo(bbox_pascal, img_height, img_width)
                        f.write(yolo_line + '\n')
            
            # Apply augmentations
            for aug_idx in range(augmentations_per_image):
                try:
                    augmented = augmentation_pipeline(image=image, bboxes=bboxes_pascal)
                    aug_image = augmented['image']
                    aug_bboxes = augmented['bboxes']
                    
                    if len(aug_bboxes) > 0:  # Only save if at least one bbox survived
                        # Save augmented image
                        base_name = os.path.splitext(img_file)[0]
                        aug_img_file = f"{base_name}_aug_{aug_idx}.jpg"
                        aug_img_path = os.path.join(output_images_dir, aug_img_file)
                        cv2.imwrite(aug_img_path, cv2.cvtColor(aug_image, cv2.COLOR_RGB2BGR))
                        
                        # Save augmented labels
                        aug_label_file = f"{base_name}_aug_{aug_idx}.txt"
                        aug_label_path = os.path.join(output_labels_dir, aug_label_file)
                        with open(aug_label_path, 'w') as f:
                            for bbox_pascal in aug_bboxes:
                                yolo_line = convert_pascal_voc_to_yolo(bbox_pascal, img_height, img_width)
                                f.write(yolo_line + '\n')
                except Exception as e:
                    print(f"⚠️  Error augmenting {img_file}: {str(e)}")
                    continue
        
        print(f"✓ Completed {split} augmentation")

def update_data_yaml(output_root, data_yaml_path, original_yaml_path):
    """Update data.yaml to point to augmented dataset"""
    with open(original_yaml_path, 'r') as f:
        yaml_content = f.read()
    
    # Replace paths
    yaml_content = yaml_content.replace(
        "Dataset\\", 
        os.path.basename(output_root) + "\\"
    )
    
    with open(data_yaml_path, 'w') as f:
        f.write(yaml_content)
    
    print(f"\n✓ Updated data.yaml for augmented dataset")

if __name__ == '__main__':
    dataset_root = r"c:\Users\PRATHAMESH\OneDrive\Desktop\Ai\Dataset"
    output_root = r"c:\Users\PRATHAMESH\OneDrive\Desktop\Ai\Dataset_Augmented"
    original_yaml = r"c:\Users\PRATHAMESH\OneDrive\Desktop\Ai\Dataset\data.yaml"
    new_yaml = r"c:\Users\PRATHAMESH\OneDrive\Desktop\Ai\Dataset_Augmented\data.yaml"
    
    print("\n" + "="*60)
    print("AADHAR CARD DATASET AUGMENTATION PIPELINE")
    print("="*60)
    print(f"Source Dataset: {dataset_root}")
    print(f"Output Dataset: {output_root}")
    print(f"Augmentations per image: 3")
    print("="*60)
    
    # Create augmented dataset
    augment_dataset(dataset_root, output_root, augmentations_per_image=3)
    
    # Copy and update data.yaml
    os.makedirs(output_root, exist_ok=True)
    shutil.copy(original_yaml, new_yaml)
    
    print("\n" + "="*60)
    print("AUGMENTATION COMPLETE!")
    print("="*60)
    print(f"✓ Augmented dataset created at: {output_root}")
    print(f"✓ To use augmented dataset, update train.py to use: {new_yaml}")
    print("\nAugmentation techniques applied:")
    print("  • Rotations (0-25°)")
    print("  • Perspective transforms")
    print("  • Gaussian noise & blur")
    print("  • Motion blur")
    print("  • Brightness/contrast variations")
    print("  • Color jittering & hue shift")
    print("  • Scaling & affine transforms")
    print("  • Elastic distortions")
    print("  • Weather effects (rain, fog, glare)")
    print("  • Random occlusion")
    print("="*60 + "\n")
