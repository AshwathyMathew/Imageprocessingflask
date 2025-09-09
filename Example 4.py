#import library
import cv2
image = cv2.imread("Flower.jpeg", 0)
cv2.imshow("Gray Flower", image)
cv2.waitKey(0)
cv2.destroyAllWindows()
image = cv2.imread("Flower.jpeg", 1)
cv2.imshow("Colour Flower", image)
cv2.waitKey(0)
cv2.destroyAllWindows()
