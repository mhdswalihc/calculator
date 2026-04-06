import cv2

# # 1. Load image
# img = cv2.imread('/home/swalih/Desktop/Open CV/photos/image.png')

# # 2. Convert to grayscale
# gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# # 3. Blur (remove noise)
# blur = cv2.GaussianBlur(gray, (5, 5), 0)

# # 4. Edge detection
# edges = cv2.Canny(blur, 75, 200)

# # 5. Threshold (make it look like scanned)
# _, thresh = cv2.threshold(gray, 150, 255, cv2.THRESH_BINARY)


# adaptive=cv2.adaptiveThreshold(edges,255,
#                                cv2.ADAPTIVE_THRESH_MEAN_C,
#                                cv2.THRESH_BINARY,
#                                11,2)


# # Show results
# cv2.imshow("Original", img)
# cv2.imshow("Edges", edges)
# cv2.imshow("Scanned (Simple)", adaptive)

# cv2.waitKey(0)
# cv2.destroyAllWindows()


img=cv2.imread('photos/Doflomingo.png')

img=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
blur=cv2.GaussianBlur(img,(5,5),0)
canny=cv2.Canny(blur,75,125)
re=cv2.resize(canny,(1000,700))

thre=cv2.adaptiveThreshold(img,255,cv2.THRESH_BINARY,cv2.ADAPTIVE_THRESH_MEAN_C,11,2)

cv2.imwrite("dff.png",thre)




cv2.imshow("Doffy",img)
cv2.imshow("Doffy1",thre)
cv2.waitKey(0)
    