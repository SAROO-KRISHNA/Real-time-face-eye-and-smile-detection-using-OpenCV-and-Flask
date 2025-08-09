import cv2

# Try both options for the cascade classifier
try:
    face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
except:
    face_cascade = cv2.CascadeClassifier(r'C:\Users\HP\OneDrive\Desktop\face detection\haarcascade_frontalface_default.xml')

# Try different camera indices if 0 doesn't work
for camera_index in [0, 1, 2]:
    cap = cv2.VideoCapture(camera_index)
    if cap.isOpened():
        print(f"Using camera index: {camera_index}")
        break
else:
    print("Error: Could not open any camera")
    exit()

while True:
    ret, frame = cap.read()
    if not ret:
        print("Error: Could not read frame")
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=4)

    for (x, y, w, h) in faces:
        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)

    cv2.imshow("Face Detection", frame)
    if cv2.waitKey(1) == 27:  # Press Esc to exit
        break

cap.release()
cv2.destroyAllWindows()