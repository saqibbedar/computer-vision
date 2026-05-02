"""
Histogram Equalization (Manual Implementation)

This program performs histogram equalization on a grayscale image
to enhance its contrast.

Steps involved:
1. Read a grayscale image using OpenCV
2. Compute histogram of pixel intensities (0–255)
3. Normalize histogram to get probability distribution
4. Compute Cumulative Distribution Function (CDF)
5. Build a mapping function using CDF
6. Transform the image using this mapping
7. Display original and equalized images
8. Plot histograms before and after equalization

Purpose:
- Improve contrast in low-contrast images
- Redistribute pixel intensities more evenly across range (0–255)

Note:
- This is a manual implementation (not using cv2.equalizeHist)
- Useful for understanding how histogram equalization works internally
"""

import cv2
import matplotlib.pyplot as plt
import numpy as np

# image path
image_path = "../../../assets/lenna.png"

# read image
image = cv2.imread(image_path, 0)           # 0 = grayscale

# if no image
if image is None:
    print("Image not found")
else:
    # Step 1: Compute Histogram h(rk) = nk
    hist = [0] * 256

    for row in image:
        for pixel in row:
            hist[pixel] += 1


    # Plot Histogram Original Image
    plt.bar(range(256), hist)
    plt.title("Original Histogram")
    plt.show()


    # Step 2: Normalize Histogram p(rk) = nk/n

    total_pixels = image.shape[0] * image.shape[1]

    prob = [h / total_pixels for h in hist]


    # Step 3: Compute CDF 

    cdf = [0] * 256
    cdf[0] = prob[0]

    for i in range(1,256):
        cdf[i] = cdf[i-1] + prob[i]



    # Step 4: Mapping function

    mapping = [int(255 * c) for c in cdf]


    # Step 5: Apply transformation

    equalized = np.zeros_like(image)

    for i in range(image.shape[0]):
        for j in range(image.shape[1]):
            equalized[i][j] = mapping[image[i][j]]


    # show image

    # cv2.imshow("Original", image)
    # cv2.imshow("Equalized", equalized)
    # cv2.waitKey(0)
    # cv2.destroyAllWindows()

    hist_eq = [0] * 256

    for row in equalized:
        for pixel in row:
            hist_eq[pixel] += 1

    plt.bar(range(256), hist_eq)
    plt.title("Equalized Histogram")
    plt.show()