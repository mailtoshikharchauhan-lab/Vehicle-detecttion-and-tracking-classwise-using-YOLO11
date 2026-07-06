# -----------------------------------------
# Configuration
# -----------------------------------------

# Path to YOLO model weights
MODEL_PATH = "../models/yolo11l.pt"

# Path to input video
VIDEO_PATH = "../test_videos/4.mp4"

# Y-coordinate of the counting line
LINE_Y_RED = 430

# X-range of the counting line (start_x, end_x)
LINE_X_RANGE = (690, 1130)

# Class indices to track (vehicle-related COCO classes)
TRACK_CLASSES = [1, 2, 3, 5, 6, 7]

# Window title for display
WINDOW_NAME = "YOLO Object Tracking & Counting"