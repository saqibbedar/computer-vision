# Digitization implies approximation of a real scene

"""
    Two process:
    1. Sampling -> spatial resolution
        How many pixels
    2. Quantization -> Intensity resolution
        How many intensity levels (0-255)
"""

image = [
    [0, 50, 100, 150, 200],
    [10, 60, 110, 160, 210],
    [20, 70, 120, 170, 220],
    [30, 80, 130, 180, 230],
    [40, 90, 140, 190, 240]
]

def quantize(pixel):
    return (pixel // 64) * 64  # reduce to 4 levels

new_image = [[quantize(p) for p in row] for row in image]

for row in new_image:
    print(row)