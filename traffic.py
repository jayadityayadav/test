import cv2
import time
from ultralytics import YOLO

# Load YOLOv8 model
model = YOLO("yolov8n.pt")

# Open video file (or use 0 for webcam)
cap = cv2.VideoCapture("traffic.mp4")

if not cap.isOpened():
    print("Error: Could not open video.")
    exit()

# Detect these classes
detect_classes = ["person", "car", "truck", "bus", "motorcycle"]

# Create large resizable window
cv2.namedWindow("Smart Traffic Detector", cv2.WINDOW_NORMAL)
cv2.resizeWindow("Smart Traffic Detector", 1280, 720)

frame_no = 0
prev_time = time.time()
fps_list = []

while True:
    ret, frame = cap.read()

    if not ret:
        break

    frame_no += 1

    person_count = 0
    vehicle_count = 0

    # Run YOLO detection
    results = model(frame, verbose=False)

    for box in results[0].boxes:

        conf = float(box.conf[0])

        if conf < 0.5:
            continue

        cls_id = int(box.cls[0])
        class_name = model.names[cls_id]

        if class_name not in detect_classes:
            continue

        # Blue for people, Green for vehicles
        if class_name == "person":
            person_count += 1
            color = (255, 0, 0)
        else:
            vehicle_count += 1
            color = (0, 255, 0)

        x1, y1, x2, y2 = map(int, box.xyxy[0])

        # Bounding box
        cv2.rectangle(frame, (x1, y1), (x2, y2), color, 2)

        # Label
        label = f"{class_name} {conf:.2f}"

        cv2.putText(
            frame,
            label,
            (x1, y1 - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.5,
            color,
            2
        )

    # ---------------- HEADER ----------------
    cv2.rectangle(
        frame,
        (0, 0),
        (frame.shape[1], 50),
        (255, 0, 0),
        -1
    )

    cv2.putText(
        frame,
        "SMART TRAFFIC DETECTOR",
        (20, 32),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.9,
        (255, 255, 255),
        2
    )

    # ---------------- COUNTS ----------------
    cv2.putText(
        frame,
        f"People: {person_count}",
        (20, 90),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (255, 0, 0),
        2
    )

    cv2.putText(
        frame,
        f"Vehicles: {vehicle_count}",
        (20, 130),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (0, 255, 0),
        2
    )

    # ---------------- TRAFFIC STATUS ----------------
    total_objects = person_count + vehicle_count

    if total_objects <= 5:
        status = "LOW"
        status_color = (0, 255, 0)

    elif total_objects <= 15:
        status = "MEDIUM"
        status_color = (0, 255, 255)

    else:
        status = "HIGH"
        status_color = (0, 0, 255)

    cv2.putText(
        frame,
        f"Traffic: {status}",
        (20, 170),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        status_color,
        2
    )

    # ---------------- FPS ----------------
    current_time = time.time()

    fps = 1 / max(current_time - prev_time, 0.0001)
    prev_time = current_time

    fps_list.append(fps)

    if len(fps_list) > 30:
        fps_list.pop(0)

    avg_fps = sum(fps_list) / len(fps_list)

    cv2.putText(
        frame,
        f"FPS: {avg_fps:.1f}",
        (frame.shape[1] - 180, 30),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (255, 255, 255),
        2
    )

    # ---------------- FRAME NUMBER ----------------
    cv2.putText(
        frame,
        f"Frame: {frame_no}",
        (frame.shape[1] - 220, frame.shape[0] - 20),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (255, 255, 255),
        2
    )

    # ---------------- DISPLAY ----------------
    display_frame = cv2.resize(frame, (1280, 720))

    cv2.imshow("Smart Traffic Detector", display_frame)

    key = cv2.waitKey(1) & 0xFF

    # Save screenshot
    if key == ord('s'):
        cv2.imwrite("screenshot.jpg", frame)
        print("Screenshot saved!")

    # Quit
    if key == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()