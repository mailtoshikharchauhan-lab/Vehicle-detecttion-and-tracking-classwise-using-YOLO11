# Vehicle Detection and Tracking (Classwise) using YOLO11

Real-time vehicle detection, tracking, and classwise counting using **YOLO11** and **OpenCV**. The system detects vehicles (car, bus, truck, motorcycle, bicycle, etc.), tracks them frame-to-frame with unique IDs, and counts them classwise as they cross a defined line in the video.

## Demo

Vehicles are detected with bounding boxes and tracking IDs, and a running classwise count is displayed on screen as vehicles cross the counting line.

## Features

- Real-time object detection using YOLO11
- Multi-object tracking with persistent IDs (via Ultralytics tracker)
- Classwise vehicle counting (car, bus, truck, motorcycle, bicycle, train)
- Line-crossing based counting logic to avoid duplicate counts
- Clean, modular codebase (config, detector, counter, visualizer separated)

## Project Structure

```
Realtime-VehicleTracking/
├── models/                 # (optional) model weights storage
├── outputs/                # output files (ignored in git)
├── screenshots/            # demo screenshots
├── src/
│   ├── config.py           # configuration constants (paths, line coords, classes)
│   ├── detector.py         # YOLO model loading and detection extraction
│   ├── counter.py          # classwise line-crossing counting logic
│   ├── visualizer.py       # drawing boxes, labels, line, and counts on frames
│   └── main.py             # entry point — runs the detection/tracking loop
├── test_videos/            # sample input videos
├── requirements.txt
├── .gitignore
└── README.md
```

## Requirements

- Python 3.9+
- A CUDA-capable GPU is recommended for real-time performance (CPU also works, but slower)

## Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/mailtoshikharchauhan-lab/Vehicle-detecttion-and-tracking-classwise-using-YOLO11.git
   cd Vehicle-detecttion-and-tracking-classwise-using-YOLO11
   ```

2. **Create and activate a virtual environment:**
   ```bash
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Add a test video** to the `test_videos/` folder (or update the path in `src/config.py`).

## Usage

Run the main script from the `src/` directory:

```bash
cd src
python main.py
```

- Press **`q`** to quit the video window.
- Detected vehicles are shown with bounding boxes, tracking IDs, and class names.
- Classwise counts update live in the top-left corner as vehicles cross the red counting line.

## Configuration

All key settings live in `src/config.py`:

| Setting         | Description                                      |
|-----------------|---------------------------------------------------|
| `MODEL_PATH`    | Path to YOLO model weights                        |
| `VIDEO_PATH`    | Path to input video                               |
| `LINE_Y_RED`    | Y-coordinate of the counting line                 |
| `LINE_X_RANGE`  | X-range (start, end) of the counting line         |
| `TRACK_CLASSES` | COCO class indices to detect/track (vehicles only)|

## How It Works

1. Each frame is passed to the YOLO model with tracking enabled (`model.track()`), which returns bounding boxes, class predictions, confidence scores, and persistent tracking IDs.
2. Each detection is drawn on the frame with its tracking ID and class label.
3. When an object's center point crosses the counting line (and hasn't been counted before), its class-wise count is incremented.
4. The running counts are displayed on the frame in real time.

## License

This project is open-source and available for personal and educational use.
