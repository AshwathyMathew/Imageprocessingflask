#import library
from skimage import io
import matplotlib.pyplot as plt
image=io.imread("Flower.jpeg")
print(type(image))
plt.imshow(image)
plt.show()