import cv2
import face_recognition
import numpy as np
import easygui

# Constants
MIN_AREA = 15000  # Minimum area in pixels to trigger a warning (adjust as needed)
FOCAL_LENGTH = 400
AVG_FACE_WIDTH = 14  # in cm



# Initialize camera
CAP = cv2.VideoCapture(0)

def calculate_face_area(top, right, bottom, left):
    # Calculate the area of the face in pixels
    width = right - left
    height = bottom - top
    return width * height

def measure_dist(face_width_pixels):
    # Measure distance based on face width in pixels
    if face_width_pixels == 0:
        return float('inf')  # Avoid division by zero
    return (AVG_FACE_WIDTH * FOCAL_LENGTH) / face_width_pixels

if not CAP.isOpened():
    print("Camera cannot be opened")
    exit()

while True:
    RET, FRAME = CAP.read()
    
    if not RET:
        print("Failed to grab frame")
        exit()

    # Detect faces in the frame
    frame_locations = face_recognition.face_locations(FRAME)
    
    for top, right, bottom, left in frame_locations:
        # Calculate the area of the face
        face_area = calculate_face_area(top, right, bottom, left)
        
        # Draw a rectangle around the face
        cv2.rectangle(FRAME, (left, top), (right, bottom), (255, 0, 0), 2)
        
        # Calculate face width in pixels
        face_width_pixels = right - left
        
        # Measure the distance
        distance = measure_dist(face_width_pixels)
        
        # Display the distance and area on the frame
        cv2.putText(FRAME, f"{distance:.2f} cm", (left, top - 10), cv2.FONT_HERSHEY_COMPLEX, 0.5, (0, 255, 0), 2)
        cv2.putText(FRAME, f"Area: {face_area} px", (left, top - 30), cv2.FONT_HERSHEY_COMPLEX, 0.5, (0, 255, 0), 2)
        
        # Check if the face area is below the minimum threshold
        if face_area < MIN_AREA:
            
            for i in range (2):
              i += 1
              easygui.msgbox("The face area is too small! Adjust your distance.", title='Warning')

            cv2.putText(FRAME, "Warning: Face area too small!", (50, 50), cv2.FONT_HERSHEY_COMPLEX, 0.5, (0, 0, 255), 2)
        
        
    # Show the frame
    cv2.imshow('Face Detection', FRAME)
    
    if cv2.waitKey(1) == 27:
        break

CAP.release()
cv2.destroyAllWindows()
 


