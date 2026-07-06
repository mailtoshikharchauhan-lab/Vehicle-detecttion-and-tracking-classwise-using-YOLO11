from collections import defaultdict

from config import LINE_Y_RED


class VehicleCounter:
    """Tracks class-wise counts of objects that cross the counting line."""

    def __init__(self, line_y=LINE_Y_RED):
        self.line_y = line_y
        # Dictionary to store class-wise counts
        self.class_counts = defaultdict(int)
        # Set to store IDs that have already crossed the line
        self.crossed_ids = set()

    def update(self, cy, track_id, class_name):
        # -----------------------------------------
        # Vehicle Counting Logic
        # -----------------------------------------
        if cy > self.line_y and track_id not in self.crossed_ids:
            self.crossed_ids.add(track_id)
            self.class_counts[class_name] += 1
