import cv2 
import numpy as np

def to_gray(image):  
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    return cv2.cvtColor(gray, cv2.COLOR_GRAY2BGR)  

def blur_image(image):
    return cv2.GaussianBlur(image, (5, 5), 0)

def sharpen_image(image):
    kernel = np.array([[0, -1, 0],
                       [-1, 5, -1],
                       [0, -1, 0]])
    return cv2.filter2D(image, -1, kernel)

def flip_horizontal(image):  
    return cv2.flip(image, 1)

def flip_vertical(image):  
    return cv2.flip(image, 0)
def adjust_contrast(image, alpha=1.0, beta=0.0):
    """
    Chỉnh độ tương phản và độ sáng của ảnh.
    alpha > 1.0: tăng tương phản
    alpha < 1.0: giảm tương phản
    beta > 0: tăng sáng
    beta < 0: giảm sáng
    """
    return cv2.convertScaleAbs(image, alpha=alpha, beta=beta)