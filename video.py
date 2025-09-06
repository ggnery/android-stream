import cv2

def run_video():
    cap = cv2.VideoCapture("/dev/video2", cv2.CAP_V4L2)

    if not cap.isOpened():
        print("Error: Could not open video device")
        exit()

    width = cap.get(cv2.CAP_PROP_FRAME_WIDTH)
    height = cap.get(cv2.CAP_PROP_FRAME_HEIGHT)
    fps = cap.get(cv2.CAP_PROP_FPS)
    print(f"Camera properties: {width}x{height} @ {fps}fps")
    
    while True:
        ret, frame = cap.read()
        
        if ret:
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            
            cv2.imshow('Original', frame)
            cv2.imshow('Grayscale', gray)
        
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
        
if __name__ == "__main__":
    run_video()