import cv2
import os

# Load the pre-trained Haar Cascade classifier for face detection
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

# Function to create a directory for user images
def create_user_directory(user_id):
    save_path = f"faces/{user_id}"
    if not os.path.exists(save_path):
        os.makedirs(save_path)
        print(f"Directory created: {save_path}")
    else:
        print(f"Directory {save_path} already exists.")
    return save_path

# Initialize webcam (0 for default camera)
webcam = cv2.VideoCapture(0)

if not webcam.isOpened():
    print("Error: Could not open webcam.")
    exit()

# Prompt for user ID or name
user_id = input("Enter Email : ")
save_path = create_user_directory(user_id)

# Initialize variables for image saving
image_count = 0
max_images = 100  # Number of face images to save

print("Press 'q' to stop capturing or wait for the process to complete.")
# Loop to continuously get frames from the webcam
while True:
    # Capture frame-by-frame from the webcam
    ret, frame = webcam.read()

    if not ret:
        print("Error: Failed to capture image.")
        break

    # Convert the frame to grayscale
    gray_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # Detect faces in the grayscale frame
    faces = face_cascade.detectMultiScale(gray_frame, scaleFactor=1.1, minNeighbors=5, minSize=(100, 100))

    # Loop over the detected faces
    for (x, y, w, h) in faces:
        # Draw a rectangle around the detected face (for visual feedback)
        cv2.rectangle(frame, (x, y), (x + w, y + h), (255, 0, 0), 2)

        # Save the grayscale image if we haven't reached the max image count
        if image_count < max_images:
            face_filename = f"{save_path}/face_{image_count}.jpg"
            cv2.imwrite(face_filename, gray_frame[y:y + h, x:x + w])  # Save the grayscale image of the face

            # Increment the image count
            image_count += 1

            # Print the number of images saved so far
            print(f"Saved {image_count} of {max_images} images.")

    # Display the frame with the bounding box
    cv2.imshow('Face Detection', frame)

    # Break out if the maximum number of images has been saved
    # Press 'q' to manually stop capturing
    if image_count >= max_images or cv2.waitKey(200) & 0xFF == ord('q'):
        print(f"Reached maximum images to save. Stopping registration.")
        break


# Release the webcam and close all OpenCV windows
webcam.release()
cv2.destroyAllWindows()

print(f"Image capturing completed. {image_count} images saved to {save_path}.")