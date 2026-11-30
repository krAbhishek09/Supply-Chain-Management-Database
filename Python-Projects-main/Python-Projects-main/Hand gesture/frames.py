import cv2
import os

def extract_frames(video_path, output_folder, interval=30):
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)
    
    cap = cv2.VideoCapture(video_path)
    frame_count = 0
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        if frame_count % interval == 0:
            frame_name = os.path.join(output_folder, f"frame_{frame_count}.jpg")
            cv2.imwrite(frame_name, frame)
        frame_count += 1
    cap.release()

video_path = 'C:/Users/Hp/OneDrive/Desktop/cnn/video.mp4'
output_folder = 'C:/Users/Hp/OneDrive/Desktop/cnn'
extract_frames(video_path, output_folder)
