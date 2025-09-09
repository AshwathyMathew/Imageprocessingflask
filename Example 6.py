import cv2
image=cv2.imread("Flower.jpeg")
cv2.imshow('Original', image)
cv2.waitKey(0)
(row, col) = image.shape[0:2]
for i in range(row):
    for j in range(col):
            image[i, j] = sum(image[i,j]) *0.33
cv2.imshow('Grayscale Image', image)
cv2.waitKey(0)
cv2.destroyAllWindows()