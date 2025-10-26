import cv2
import numpy as np

#image 1
img1 = cv2.imread("C:/Open CV/tree.jpg", cv2.IMREAD_COLOR)
#img2
img2 = cv2.imread("C:/Open CV/sunset.jpg", cv2.IMREAD_COLOR)


#resized images
resized_img1 = cv2.resize(img1,(900,500))
resized_img2 = cv2.resize(img2,(900,500))

#added images
added_images = cv2.addWeighted(resized_img1,0.7,resized_img2,0.7,0)

cv2.imshow("Added images",added_images)
cv2.waitKey(0)

#subtracted images

subtracted_images = cv2.subtract(resized_img1,resized_img2)
cv2.imshow("Subtracted images", subtracted_images)
cv2.waitKey(0)

#Blurred images
kernel = np.ones((3,3), np.uint8)

eroded_img = cv2.erode(resized_img1 , kernel)

cv2.imshow("Eroded Image", eroded_img)

cv2.waitKey(0)

blurred_img = cv2.GaussianBlur(resized_img1,(3,3),0)

cv2.imshow("Gaussian Blur Image", blurred_img)

cv2.waitKey(0)

blurred_img2 = cv2.medianBlur(resized_img1 ,3)
cv2.imshow("Median Blur Image", blurred_img2)

cv2.waitKey(0)

blurred_img3 = cv2.bilateralFilter(resized_img1, 3, 500, 500)

cv2.imshow("Bilateral Blur Image", blurred_img3)

cv2.waitKey(0)
