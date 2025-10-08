import cv2

print("Testing camera access...")

# Try to open the camera
cap = cv2.VideoCapture(0)

# Check if camera opened successfully
if not cap.isOpened():
    print("Error: Could not open camera.")
    print("Possible reasons:")
    print("1. Camera is being used by another application")
    print("2. Camera permissions are not granted")
    print("3. Camera driver issues")
    print("4. Incorrect camera index (0)")
else:
    print("Camera opened successfully!")
    print("Press 'q' to quit the camera preview")
    
    # Try to read a frame
    ret, frame = cap.read()
    if ret:
        print("Successfully captured a frame")
        # Save the frame
        cv2.imwrite("camera_test_image.jpg", frame)
        print("Saved test image as camera_test_image.jpg")
        
        # Show the frame
        cv2.imshow('Camera Test', frame)
        print("Showing camera feed. Press 'q' to quit.")
        while True:
            ret, frame = cap.read()
            if not ret:
                print("Failed to grab frame")
                break
            cv2.imshow('Camera Test', frame)
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break
    else:
        print("Error: Could not read frame from camera.")
        print("Possible reasons:")
        print("1. Camera hardware issue")
        print("2. Camera driver issue")
    
    # Release the camera
    cap.release()
    cv2.destroyAllWindows()

print("Camera test completed.")
