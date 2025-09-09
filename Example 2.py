#import library
import matplotlib.image as mpimg
import matplotlib.pyplot as plt
image = mpimg.imread("Flower.jpeg")
print(type(image))
image.shape
plt.imshow(image)
plt.colorbar()
plt.show()
print(image.shape)