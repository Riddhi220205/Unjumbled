import cv2
import os

# 🧩 CONFIG
frame_folder = "C:\\Users\\91898\\Desktop\\frames_tmp"        # your folder containing .jpg or .png frames
output_video = "C:\\Users\\91898\\Desktop\\unjumbled_video.mp4"     # desired output video file
fps = 30                                 # frames per second (same as your original video)

# 🔍 Get all frame filenames (sorted by name)
frames = sorted(os.listdir(frame_folder))

# 📏 Read the first frame to get size
first_frame = cv2.imread(os.path.join(frame_folder, frames[0]))
height, width, _ = first_frame.shape

# 🎥 Create the video writer
out = cv2.VideoWriter(output_video, cv2.VideoWriter_fourcc(*'mp4v'), fps, (width, height))

# 🧱 Write all frames into the video
for f in frames:
    frame_path = os.path.join(frame_folder, f)
    frame = cv2.imread(frame_path)
    out.write(frame)

out.release()
print(f"✅ Video saved as {output_video}")
