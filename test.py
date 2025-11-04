import cv2

video_path = "/Users/laipoyu/Desktop/OPENCV_YOLO_PROJECTS/basketball_analysis/input_videos/AU_basketball_sample_vid.mp4"
cap = cv2.VideoCapture(video_path)

fps = cap.get(cv2.CAP_PROP_FPS)
frame_count = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
duration = frame_count / fps

print(f"FPS: {fps}")
print(f"總影格數: {frame_count}")
print(f"影片長度: {duration:.2f} 秒")

cap.release()