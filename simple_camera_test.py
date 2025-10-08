import cv2
import time

print("Starting camera test...")

try:
    # Open the camera
    print("Opening camera...")
    cap = cv2.VideoCapture(0)
    
    if not cap.isOpened():
        print("Error: Could not open camera.")
        exit()
    
    print("Camera opened successfully!")
    
    # Read a few frames
    print("Reading frames...")
    for i in range(10):
        ret, frame = cap.read()
        if ret:
            print(f"Frame {i+1} captured successfully")
            # Display the frame (optional)
            cv2.imshow('Camera Test', frame)
            # Wait for a short time and check for 'q' key press
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break
        else:
            print(f"Error: Could not read frame {i+1}")
        time.sleep(0.1)  # Small delay between frames
    
    # Release the camera
    print("Releasing camera...")
    cap.release()
    cv2.destroyAllWindows()
    print("Camera released successfully!")
    
except Exception as e:
    print(f"An error occurred: {e}")
    # Make sure to release the camera even if an error occurs
    try:
        cap.release()
        cv2.destroyAllWindows()
    except:
        pass

print("Camera test completed.")
