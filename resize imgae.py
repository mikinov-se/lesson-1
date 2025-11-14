import cv2

# Load the image from the same directory
image = cv2.imread(r"C:\Users\ADMIN\Documents\Codes\AI EXPERT prime\Module 2\lesson 1\images\kitten.jpeg")

# Check if the image loaded successfully
if image is None:
    print("Error: Image not found or cannot be loaded!")
else:
    print("Image loaded successfully!")
    print(f"Image Dimensions: {image.shape}")  # (Height, Width, Channels)

    # Display the image (Replit does not support cv2.imshow, so use matplotlib)
    import matplotlib.pyplot as plt

    plt.imshow(cv2.cvtColor(image, cv2.COLOR_BGR2RGB))
    plt.axis('off')  # Hide axis
    plt.show()
