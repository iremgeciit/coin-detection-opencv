import cv2
import matplotlib.pyplot as plt



# Read input image
image = cv2.imread("../images/coins.jpg")

# Convert BGR to RGB
image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

# Convert to grayscale
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# Gaussian Blur
blur = cv2.GaussianBlur(gray, (5, 5), 0)

# Otsu Threshold
otsu_value, threshold = cv2.threshold(
    blur,
    0,
    255,
    cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU
)

print(f"Otsu Threshold Value: {otsu_value}")

# Morphology
kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))

opening = cv2.morphologyEx(
    threshold,
    cv2.MORPH_OPEN,
    kernel

)


# Detect contours
contours, hierarchy = cv2.findContours(
    opening,
    cv2.RETR_EXTERNAL,
    cv2.CHAIN_APPROX_SIMPLE

)

print(f"Detected Coins: {len(contours)}")


# Copy original image
result = image_rgb.copy()

# Draw contours
cv2.drawContours(
    result,
    contours,
    -1,
    (0, 255, 0),
    2
)

plt.figure(figsize=(25,5))


titles = [
    "Original",
    "Grayscale",
    "Gaussian Blur",
    "Threshold",
    "Morphology",
    "Contours"
]


images = [
    image_rgb,
    gray,
    blur,threshold,
    opening,
    result
]


for i in range(len(images)):
    plt.subplot(1,6,i+1)

    if len(images[i].shape)==2:
        plt.imshow(images[i],cmap="gray")

    else:
        plt.imshow(images[i])

    plt.title(titles[i])
    plt.axis("off")



plt.tight_layout()
plt.savefig(
    "../outputs/step6_contours.png",
    dpi=300,
    bbox_inches="tight"

)
plt.show() 