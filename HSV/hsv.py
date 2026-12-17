import cv2

# Read image
image = cv2.imread("1.png")
image = cv2.resize(image,(1024,520))
if image is None:
    print("Error: Image not found")
    exit()

# BGR to HSV
hsv = cv2.cvtColor(
    image,
    cv2.COLOR_BGR2HSV
)

# HSV range of satellite image
lower_green = (70, 40, 30)
upper_green = (105, 255, 180)

#vegetation mask
mask = cv2.inRange(
    hsv,
    lower_green,
    upper_green
)

#contours
contours, hierarchy = cv2.findContours(
    mask,
    cv2.RETR_EXTERNAL,
    cv2.CHAIN_APPROX_SIMPLE
)

# Detect vegetation regions
for contour in contours:

    area = cv2.contourArea(contour)
# Ignore small regions
    if area > 500:

        x, y, w, h = cv2.boundingRect(contour)

# bounding box
        cv2.rectangle(
            image,
            (x, y),
            (x + w, y + h),
            (0, 255, 0),
            2
        )

        # Add label
        cv2.putText(
            image,
            "Vegetation",
            (x, y - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (0, 255, 0),
            2
        )

# Display mask
cv2.imshow("Vegetation Mask", mask)

# Display detection
cv2.imshow("Vegetation Detection", image)

cv2.waitKey(0)
cv2.destroyAllWindows()
