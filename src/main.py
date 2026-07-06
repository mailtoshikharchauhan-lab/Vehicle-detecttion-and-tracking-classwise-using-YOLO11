import cv2

from config import VIDEO_PATH, WINDOW_NAME
from detector import Detector
from counter import VehicleCounter
from visualizer import draw_counting_line, draw_detection, draw_class_counts


def main():
    # Load YOLO model
    detector = Detector()

    # Open the input video
    cap = cv2.VideoCapture(VIDEO_PATH)

    # Vehicle counter (holds class-wise counts and crossed IDs)
    counter = VehicleCounter()

    # Read video frame by frame
    while cap.isOpened():
        # Read one frame
        ret, frame = cap.read()
        # Stop if video ends
        if not ret:
            break

        # -----------------------------------------
        # Run YOLO Tracking
        # -----------------------------------------
        results = detector.track(frame)

        # Draw the counting line
        draw_counting_line(frame)

        # -----------------------------------------
        # Check if detections exist
        # -----------------------------------------
        detections = detector.extract_detections(results)
        if detections is not None:
            boxes, track_ids, class_indices, confidences = detections

            # -----------------------------------------
            # Loop through every detected object
            # -----------------------------------------
            for box, track_id, class_idx, conf in zip(
                boxes,
                track_ids,
                class_indices,
                confidences,
            ):
                # Get class name
                class_name = detector.names[class_idx]

                # Draw bounding box, center point, ID and class label
                cx, cy = draw_detection(frame, box, track_id, class_name)

                # Update counting logic
                counter.update(cy, track_id, class_name)

            # Display Class-wise Counts
            draw_class_counts(frame, counter.class_counts)

        # -----------------------------------------
        # Display Output Frame
        # -----------------------------------------
        cv2.imshow(WINDOW_NAME, frame)

        # Press 'q' to quit
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    # -----------------------------------------
    # Release Resources
    # -----------------------------------------
    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
