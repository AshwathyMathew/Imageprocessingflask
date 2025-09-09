#import library
from PIL import Image
import numpy as np
image=Image.open("Flower.jpeg")
image.show()
print(type(image))
print(image.format, image.size, image.mode)
image_np= np.asarray(image)
print(type(image_np))