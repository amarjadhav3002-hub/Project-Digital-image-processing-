import cv2
import numpy as np
# Load TIFF image
image = cv2.imread(
    "M-33-20-D-d-3-3.tif",
    cv2.IMREAD_COLOR
)
if image is None:
    print("Error: Cannot load TIFF image!")
    exit()
print("Original Shape:", image.shape)

# Convert BGR to HSV
hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

# Display menu
print("\n====== SATELLITE OBJECT DETECTION ======")
print("1. Vegetation")
print("2. Road")
print("3. Water")
print("4. Buildings")
print("5. All Objects")

choice = input("\nSelect an option: ")

objects = {
    "1": ("Vegetation", [30, 45, 35], [68, 255, 225]),
    "2": ("Road", [10, 15, 110], [40, 60, 210]),
    "3": ("Water", [65, 35, 140], [95, 120, 255]),
    "4": ("Buildings", [0, 70, 90], [180, 45, 255])
}

# Set screen display size
MAX_WIDTH = 1000
MAX_HEIGHT = 650

def resize_for_screen(img):
    height, width = img.shape[:2]
    scale = min(
        MAX_WIDTH / width,
        MAX_HEIGHT / height,
        1.0
    )
    new_width = int(width * scale)
    new_height = int(height * scale)
    return cv2.resize(
        img,
        (new_width, new_height),
        interpolation=cv2.INTER_AREA
    )

def detect_object(name, lower, upper):
    lower = np.array(lower)
    upper = np.array(upper)
    mask = cv2.inRange(hsv, lower, upper)

    # Remove noise
    kernel = np.ones((3, 3), np.uint8)
    mask = cv2.morphologyEx(
        mask,
        cv2.MORPH_OPEN,
        kernel
    )

    # Extract object
    result = cv2.bitwise_and(
        image, image, mask=mask
    )

    # Save original resolution
    cv2.imwrite(name.lower() + "_mask.png",mask)
    cv2.imwrite(name.lower() + "_result.png", result)

    # Resize only for display
    small_mask = resize_for_screen(mask)
    small_result = resize_for_screen(result)

    cv2.namedWindow(name + " Mask", cv2.WINDOW_NORMAL)
    cv2.namedWindow(name + " Detection", cv2.WINDOW_NORMAL)
    cv2.imshow(name + " Mask", small_mask)
    cv2.imshow(name + " Detection", small_result)
    print(name, "detection completed!")

# Process selection
if choice == "5":
    for name, lower, upper in objects.values():
        detect_object(name, lower, upper)
elif choice in objects:
    name, lower, upper = objects[choice]
    detect_object(name, lower, upper)
else:
    print("Invalid choice!")
    exit()
cv2.waitKey(0)
cv2.destroyAllWindows()

