import cv2

from config import LINE_X_RANGE, LINE_Y_RED


def draw_counting_line(frame, line_y=LINE_Y_RED, x_range=LINE_X_RANGE):
    # Draw the counting line
    cv2.line(frame, (x_range[0], line_y), (x_range[1], line_y), (0, 0, 255), 3)


def draw_detection(frame, box, track_id, class_name):
    # Bounding box coordinates
    x1, y1, x2, y2 = map(int, box)
    # Center of bounding box
    cx = (x1 + x2) // 2
    cy = (y1 + y2) // 2

    # Draw center point
    cv2.circle(frame, (cx, cy), 4, (0, 0, 255), -1)
    # Draw bounding box
    cv2.rectangle(
        frame,
        (x1, y1),
        (x2, y2),
        (0, 255, 0),
        2,
    )
    # Display Tracking ID and Class Name
    cv2.putText(
        frame,
        f"ID: {track_id} | {class_name}",
        (x1, y1 - 10),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6,
        (0, 255, 255),
        2,
    )

    return cx, cy


def draw_class_counts(frame, class_counts):
    # -----------------------------------------
    # Display Class-wise Counts
    # -----------------------------------------
    y_offset = 30
    cv2.putText(
        frame,
        "Vehicle Count",
        (50, y_offset),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (255, 255, 255),
        2,
    )
    y_offset += 35
    for class_name, count in class_counts.items():
        cv2.putText(
            frame,
            f"{class_name}: {count}",
            (50, y_offset),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 255, 0),
            2,
        )
        y_offset += 30
