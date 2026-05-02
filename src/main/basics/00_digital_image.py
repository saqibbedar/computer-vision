# What is a digital image?
"""
    A digital image is a 2D array of pixels
    
    f(x,y) -> intensity value
    
    Grayscale: single value per pixel
    RGB: 3 values per pixel 
    RGBA: 4 channels
"""

# A grayscale image (5x5)
image = [
    [0, 50, 100, 150, 200],
    [10, 60, 110, 160, 210],
    [20, 70, 120, 170, 220],
    [30, 80, 130, 180, 230],
    [40, 90, 140, 190, 240]
]

# access a pixel
print(image[2][3])          # value: 170

# image[y][x] = pixel intensity
# values range: 0(black), 1-254(other shades), 255(white)
