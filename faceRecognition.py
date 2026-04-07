import cv2
import os
import numpy as np
from sklearn.metrics import classification_report
from emailSending import send_mail
# Load the Haar Cascade classifier for face detection
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

# Create LBPH face recognizer
recognizer = cv2.face.LBPHFaceRecognizer_create()

# Function to load dataset and train the recognizer
def load_and_train_recognizer(dataset_path):
    faces = []
    labels = []
    label_dict = {}
    # Iterate through each user directory in the dataset
    for label, user_dir in enumerate(os.listdir(dataset_path)):
        user_path = os.path.join(dataset_path, user_dir)
        if not os.path.isdir(user_path):
            continue

        label_dict[label] = user_dir  # Map label to user directory

        # Read images from each user directory
        for img_name in os.listdir(user_path):
            img_path = os.path.join(user_path, img_name)
            img = cv2.imread(img_path, cv2.IMREAD_GRAYSCALE)
            if img is not None:
                faces.append(img)
                labels.append(label)

    # Train the LBPH recognizer
    recognizer.train(faces, np.array(labels))
    return recognizer, label_dict


# Specify the path to the dataset folder
dataset_path = 'faces'  # Change this to your dataset path
recognizer, label_dict = load_and_train_recognizer(dataset_path)
print(f"Training completed. Recognized IDs: {label_dict}")
# Initialize the webcam (0 for default camera)
webcam = cv2.VideoCapture(0)
detected = set()
if not webcam.isOpened():
    print("Error: Could not open webcam.")
    exit()

print("Starting face recognition. Press 'q' to stop.")

while True:
    # Capture frame-by-frame from the webcam
    ret, frame = webcam.read()
    if not ret:
        print("Error: Failed to capture image.")
        break

    # Convert the frame to grayscale
    gray_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # Detect faces in the grayscale frame
    faces_detected = face_cascade.detectMultiScale(gray_frame, scaleFactor=1.1, minNeighbors=5, minSize=(100, 100))

    # Loop over the detected faces
    for (x, y, w, h) in faces_detected:
        # Extract the face region
        face_roi = gray_frame[y:y + h, x:x + w]

        # Predict the label of the detected face
        label, confidence = recognizer.predict(face_roi)

        # Check if the confidence is above a certain threshold (e.g., 50)
        if confidence < 50:  # Lower confidence value means better match
            user_name = label_dict[label]
            text = f"{user_name}"
            box_color = (0, 255, 0)  # Green for recognized
            if user_name not in detected:
                send_mail(user_name)
                detected.add(user_name)
        else:
            text = "Unknown"
            box_color = (255, 0, 0)  # Red for unrecognized

        # Draw a rectangle around the detected face (for visual feedback)
        cv2.rectangle(frame, (x, y), (x + w, y + h), box_color, 2)

        # Display the recognized user's name above the rectangle
        cv2.putText(frame, text, (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)

    # Display the updated frame with face detection and recognition
    cv2.imshow('Face Recognition', frame)

    # Break the loop if the 'q' key is pressed
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release the webcam and close all OpenCV windows
webcam.release()
cv2.destroyAllWindows()
print("Face recognition completed.")