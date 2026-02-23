import cv2
import dlib
import face_recognition
import numpy as np
from datetime import datetime
import os

# Initialize models
detector = dlib.get_frontal_face_detector()
predictor = dlib.shape_predictor("shape_predictor_68_face_landmarks.dat")  # download this separately

# Load known faces
known_encodings = []
known_names = []
path = 'known_faces'

for filename in os.listdir(path):
    img_path = os.path.join(path, filename)
    image = face_recognition.load_image_file(img_path)
    encoding = face_recognition.face_encodings(image)[0]
    known_encodings.append(encoding)
    known_names.append(os.path.splitext(filename)[0])

# Attendance logger
def mark_attendance(name):
    with open('Attendance.csv', 'r+') as f:
        all_lines = f.readlines()
        logged_names = [line.split(',')[0] for line in all_lines]
        if name not in logged_names:
            now = datetime.now()
            f.write(f"{name},{now.strftime('%Y-%m-%d %H:%M:%S')}\n")

# Video capture
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    faces = detector(rgb)
    for face in faces:
        shape = predictor(rgb, face)
        landmarks = [(shape.part(n).x, shape.part(n).y) for n in range(36, 48)]  # eye landmarks

        # Draw eyes
        for (x, y) in landmarks:
            cv2.circle(frame, (x, y), 2, (0, 255, 0), -1)

        top, right, bottom, left = face.top(), face.right(), face.bottom(), face.left()
        face_img = rgb[top:bottom, left:right]

        try:
            encode = face_recognition.face_encodings(rgb, [(top, right, bottom, left)])[0]
            matches = face_recognition.compare_faces(known_encodings, encode)
            face_dist = face_recognition.face_distance(known_encodings, encode)

            if True in matches:
                match_idx = np.argmin(face_dist)
                name = known_names[match_idx]
                mark_attendance(name)

                # Draw box and name
                cv2.rectangle(frame, (left, top), (right, bottom), (0, 255, 0), 2)
                cv2.putText(frame, name, (left, top - 10), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
        except:
            pass

    cv2.imshow("Eye-based Attendance System", frame)
    if cv2.waitKey(1) == 27:
        break

cap.release()
cv2.destroyAllWindows()
