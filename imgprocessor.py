import numpy as np
from PIL import Image
import matplotlib.pyplot as plt

img = Image.open("image.png")
img_array = np.array(img)
gray = np.mean(img_array, axis = 2)
flipped = np.fliplr(img_array)
plt.figure(figsize = (12,6))
plt.subplot(1,3,1)
plt.imshow(img_array)
plt.title("Original")
plt.axis("off")

plt.subplot(1,3,2)
plt.imshow(gray, cmap="gray")
plt.title("Grayscale")
plt.axis("off")

plt.subplot(1,3,3)
plt.imshow(flipped)
plt.title("Flipped")
plt.axis("off")
plt.show()