import cv2
# cap = cv2.VideoCapture("C:\\Users\\CP\\Videos\\2025-06-15 10-24-39.mkv")
cap = cv2.VideoCapture(0)
force = cv2.VideoWriter_fourcc(*'XVID')
out = cv2.VideoWriter("output.avi", force, 20.0, (640, 480))
print("cap", cap)
while cap.isOpened():
    ret, frame = cap.read()
    if ret == True:
    #  frame= cv2.resize(frame, (640, 480))
     gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    
      
     cv2.imshow("color", frame)
     cv2.imshow("Gray Frame", gray)
     out.write(frame)
     if cv2.waitKey(1) & 0xFF ==ord('q'):
         break
cap.release()
cv2.destroyAllWindows()
