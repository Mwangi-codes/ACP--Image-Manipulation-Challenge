import cv2
import matplotlib.pyplot as plt
import os

image = cv2.imread('pg.png')

if image is None:
    print("Error: Image not found.")
    exit()

gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
plt.imshow(gray)

cropped = image[100:300, 200:400]

height, width = image.shape[:2]
center = (width // 2, height // 2)

rotation_matrix = cv2.getRotationMatrix2D(center, 45, 1.0)
rotated = cv2.warpAffine(image, rotation_matrix, (width, height))

brightened = cv2.add(image, 50)

os.makedirs("output_images", exist_ok=True)

cv2.imwrite("output_images/grayscale.jpg", gray)
cv2.imwrite("output_images/cropped.jpg", cropped)
cv2.imwrite("output_images/rotated.jpg", rotated)
cv2.imwrite("output_images/brightened.jpg", brightened)

cv2.imshow("Original", image)
cv2.imshow("Grayscale", gray)
cv2.imshow("Cropped", cropped)
cv2.imshow("Rotated", rotated)
cv2.imshow("Brightened", brightened)

cv2.waitKey(0)
cv2.destroyAllWindows()