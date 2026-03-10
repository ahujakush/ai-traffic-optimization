import cv2
import os

RAW_FRAME_PATH = "data/frames"
PREPROCESSED_PATH = "data/preprocessed"

os.makedirs(PREPROCESSED_PATH, exist_ok=True)

def preprocess_images():

    for file in os.listdir(RAW_FRAME_PATH):
        if file.endswith(".jpg"):
            path = os.path.join(RAW_FRAME_PATH, file)
            img = cv2.imread(path)

            # Resize
            img = cv2.resize(img, (640, 480))

            # Convert to grayscale (noise reduction)
            gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

            # Gaussian Blur
            blurred = cv2.GaussianBlur(gray, (5, 5), 0)

            output_path = os.path.join(PREPROCESSED_PATH, file)
            cv2.imwrite(output_path, blurred)

            print(f"Preprocessed {file}")

if __name__ == "__main__":
    preprocess_images()
