"""
Quick Reference: All Augmentation Techniques Applied
Shows what each augmentation does with visual examples
"""

AUGMENTATION_TECHNIQUES = {
    
    # GEOMETRIC TRANSFORMATIONS
    "1. ROTATION (±25°)": {
        "effect": "Card tilted from -25° to +25°",
        "realworld": "Scanned at an angle, hand-held camera",
        "enabled": True,
        "parameter": "degrees=25"
    },
    
    "2. TRANSLATION (±10%)": {
        "effect": "Card shifted horizontally and vertically",
        "realworld": "Card positioned off-center in frame",
        "enabled": True,
        "parameter": "translate=0.1"
    },
    
    "3. SCALING (50%-150%)": {
        "effect": "Card zoomed in or zoomed out",
        "realworld": "Card close to camera or far away",
        "enabled": True,
        "parameter": "scale=0.5"
    },
    
    "4. PERSPECTIVE TRANSFORM": {
        "effect": "Card appears skewed/warped (3D effect)",
        "realworld": "Card photographed at oblique angle",
        "enabled": True,
        "parameter": "Applied in augment_dataset.py"
    },
    
    "5. AFFINE TRANSFORM": {
        "effect": "Combination of rotation, scale, translation",
        "realworld": "Realistic variations of card positioning",
        "enabled": True,
        "parameter": "Applied in augment_dataset.py"
    },
    
    # COLOR AUGMENTATIONS
    "6. HSV HUE SHIFT (±1.5%)": {
        "effect": "Color tones shift (red→yellow→green→cyan→blue)",
        "realworld": "Different color scanners, aging",
        "enabled": True,
        "parameter": "hsv_h=0.015"
    },
    
    "7. HSV SATURATION (±70%)": {
        "effect": "Colors become pale or vibrant",
        "realworld": "Faded old documents vs new pristine cards",
        "enabled": True,
        "parameter": "hsv_s=0.7"
    },
    
    "8. HSV VALUE/BRIGHTNESS (±40%)": {
        "effect": "Overall brightness changes",
        "realworld": "Dark scans, bright overexposed scans",
        "enabled": True,
        "parameter": "hsv_v=0.4"
    },
    
    "9. BRIGHTNESS AUGMENTATION (±20%)": {
        "effect": "Image becomes 20% darker or brighter",
        "realworld": "Poor lighting conditions, different bulbs",
        "enabled": True,
        "parameter": "brightness=0.2"
    },
    
    "10. CONTRAST AUGMENTATION (±50%)": {
        "effect": "Difference between light and dark increases/decreases",
        "realworld": "High-quality crisp scan vs low-quality washed-out scan",
        "enabled": True,
        "parameter": "contrast=0.5"
    },
    
    "11. SATURATION AUGMENTATION (±50%)": {
        "effect": "Colors become gray or oversaturated",
        "realworld": "Black & white vs full color documents",
        "enabled": True,
        "parameter": "saturate=0.5"
    },
    
    "12. COLOR JITTERING": {
        "effect": "Random small shifts in individual RGB channels",
        "realworld": "Natural sensor color variations",
        "enabled": True,
        "parameter": "Applied in augment_dataset.py"
    },
    
    # BLUR & NOISE
    "13. GAUSSIAN BLUR": {
        "effect": "Image becomes blurry/out-of-focus",
        "realworld": "Camera not focused properly",
        "enabled": True,
        "parameter": "blur=True"
    },
    
    "14. MOTION BLUR": {
        "effect": "Blurred streaks in direction of movement",
        "realworld": "Camera shake, subject movement during capture",
        "enabled": True,
        "parameter": "Applied in augment_dataset.py"
    },
    
    "15. GAUSSIAN NOISE": {
        "effect": "Random noise added to all pixels",
        "realworld": "Low-quality scanner, digital artifacts, ISO noise",
        "enabled": True,
        "parameter": "Applied in augment_dataset.py"
    },
    
    "16. GLASS BLUR": {
        "effect": "Distorted through irregular medium",
        "realworld": "Scratches/dirt on scanner glass",
        "enabled": True,
        "parameter": "Applied in augment_dataset.py"
    },
    
    # DISTORTIONS
    "17. ELASTIC TRANSFORM": {
        "effect": "Non-uniform warping, wrinkles",
        "realworld": "Crumpled, bent, or worn cards",
        "enabled": True,
        "parameter": "Applied in augment_dataset.py"
    },
    
    "18. GRID DISTORTION": {
        "effect": "Grid-based local warping",
        "realworld": "Curved documents, severe wrinkles",
        "enabled": True,
        "parameter": "Applied in augment_dataset.py"
    },
    
    # WEATHER EFFECTS
    "19. RAIN EFFECT": {
        "effect": "Water drops and rain streaks",
        "realworld": "Water-damaged documents, moisture marks",
        "enabled": True,
        "parameter": "Applied in augment_dataset.py"
    },
    
    "20. FOG/HAZE": {
        "effect": "Reduced contrast, foggy appearance",
        "realworld": "Low visibility conditions, haze effect",
        "enabled": True,
        "parameter": "Applied in augment_dataset.py"
    },
    
    "21. SUN FLARE/GLARE": {
        "effect": "Bright light spots, lens flare",
        "realworld": "Reflections on glossy Aadhar surface",
        "enabled": True,
        "parameter": "Applied in augment_dataset.py"
    },
    
    "22. RANDOM OCCLUSION": {
        "effect": "Random rectangular patches removed (CoarseDropout)",
        "realworld": "Partially hidden text, covered fields, stickers",
        "enabled": True,
        "parameter": "Applied in augment_dataset.py"
    },
    
    # FLIPS
    "23. HORIZONTAL FLIP (50%)": {
        "effect": "Card flipped left-to-right",
        "realworld": "Card scanned from different orientation",
        "enabled": True,
        "parameter": "fliplr=0.5"
    },
    
    "24. VERTICAL FLIP": {
        "effect": "Card flipped upside-down",
        "realworld": "NOT applied (cards have fixed orientation)",
        "enabled": False,
        "parameter": "flipud=0.0"
    },
    
    # COMBINATION
    "25. MOSAIC AUGMENTATION": {
        "effect": "4 images combined into 1 training sample",
        "realworld": "Multiple cards in frame, improved spatial context",
        "enabled": True,
        "parameter": "mosaic=1.0"
    },
}

def print_augmentation_summary():
    print("\n" + "="*80)
    print("COMPREHENSIVE AUGMENTATION COVERAGE - AADHAR CARD DETECTION")
    print("="*80)
    
    enabled_count = 0
    for technique, details in AUGMENTATION_TECHNIQUES.items():
        if details["enabled"]:
            enabled_count += 1
            status = "✓"
        else:
            status = "✗"
        
        print(f"\n{status} {technique}")
        print(f"   Effect:      {details['effect']}")
        print(f"   Real-world:  {details['realworld']}")
        print(f"   Parameter:   {details['parameter']}")
    
    print("\n" + "="*80)
    print(f"TOTAL: {enabled_count}/{len(AUGMENTATION_TECHNIQUES)} augmentations enabled")
    print("="*80)
    
    print("\n📊 USAGE:")
    print("   Online (Recommended):    python train.py")
    print("   Offline:                 python augment_dataset.py → python train.py")
    print("\n📚 Documentation: AUGMENTATION_GUIDE.md")
    print("="*80 + "\n")

if __name__ == '__main__':
    print_augmentation_summary()
