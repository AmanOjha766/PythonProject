import cv2

# load the cascade
face_cascade = cv2.CascadeClassifier("C:/Users/Admin/AppData/Local/Programs/Python/Python313/Lib/site-packages/cv2/data/haarcascade_frontalface_default.xml")

# loading the image
#img = cv2.imread("image1.jpg")

# load the video
cap = cv2.VideoCapture(0)

while True:
  # reading frames from video
  success,img = cap.read() 

  # converting BGR image to GRAY image
  gray = cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)

  # showing gray image
  cv2.imshow("gray image",gray)

  # detects the faces in input
  faces = face_cascade.detectMultiScale(gray,1.1,4)

  # drawing rectangles to detected faces
  for (x,y,w,h) in faces:
    cv2.rectangle(img,(x,y),(x+w,y+h),(255,0,0),2)

  # showing output image and saving in our system
  cv2.imshow("output image",img)

  # getting out of the infinity loop
  k = cv2.waitKey(1)
  if k==13:
    break

# close the camera
cap.release()
cv2.destroyAllWindow()

