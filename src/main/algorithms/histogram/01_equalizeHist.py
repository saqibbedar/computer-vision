# Histogram Equalization

import cv2

image = cv2.imread('../../../assets/lenna.png', 0)

if image is None:
    print("No image found")
else:
    # built-in histogram equalization
    equalized = cv2.equalizeHist(image)

    cv2.imshow("Original", image)
    cv2.imshow("Equalized", equalized)

    cv2.waitKey(0)
    cv2.destroyAllWindows()
