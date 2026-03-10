import cv2
import os

RAW_VIDEO_PATH = "data/raw/video"
FRAME_OUTPUT_PATH = "data/frames"

os.makedirs(FRAME_OUTPUT_PATH, exist_ok=True)

FRAME_SKIP = 5  # Extract every 5th frame

def extract_frames_from_video(video_path, video_name):
    cap = cv2.VideoCapture(video_path)
    frame_count = 0
    saved_count = 0

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        if frame_count % FRAME_SKIP == 0:
            frame_filename = f"{video_name}_frame_{saved_count}.jpg"
            frame_path = os.path.join(FRAME_OUTPUT_PATH, frame_filename)
            cv2.imwrite(frame_path, frame)
            saved_count += 1

        frame_count += 1

    cap.release()
    print(f"{video_name}: Saved {saved_count} frames")

def process_all_videos():
    for file in os.listdir(RAW_VIDEO_PATH):
        if file.endswith(".avi"):
            video_path = os.path.join(RAW_VIDEO_PATH, file)
            video_name = os.path.splitext(file)[0]
            extract_frames_from_video(video_path, video_name)

if __name__ == "__main__":
    process_all_videos()
