import cv2
import os
import numpy as np
from tqdm import tqdm
from concurrent.futures import ThreadPoolExecutor
from skimage.metrics import structural_similarity as ssim


VIDEO_PATH = "C:\\Users\\91898\\Downloads\\jumbled_video.mp4"
OUTPUT_VIDEO = "C:\\Users\\91898\\Downloads\\unjumbled_video"
FRAME_DIR = "frames_tmp"
FPS = 30
MAX_WORKERS = 8


def extract_frames(video_path, out_dir):
    os.makedirs(out_dir, exist_ok=True)
    cap = cv2.VideoCapture(video_path)
    i = 0
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        cv2.imwrite(f"{out_dir}/frame_{i:03d}.jpg", frame)
        i += 1
    cap.release()
    return i


def compute_ssim_pair(args):
    i, j, gray = args
    score, _ = ssim(gray[i], gray[j], full=True)
    return i, j, score


def compute_similarity_matrix(gray_frames):
    n = len(gray_frames)
    sim = np.zeros((n, n), dtype=np.float32)
    tasks = [(i, j, gray_frames) for i in range(n) for j in range(i + 1, n)]

    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as ex:
        for i, j, score in tqdm(ex.map(compute_ssim_pair, tasks),
                                total=len(tasks), desc="SSIM"):
            sim[i, j] = sim[j, i] = score
    return sim


def reconstruct_order(sim):
    n = sim.shape[0]
    visited = np.zeros(n, bool)
    order = [0]
    visited[0] = True

    for _ in tqdm(range(n - 1), desc="Reordering"):
        last = order[-1]
        next_idx = np.argmax(np.where(~visited, sim[last], -1))
        order.append(next_idx)
        visited[next_idx] = True
    return order



def write_video(frames, order, out_path, fps):
    h, w, _ = frames[0].shape
    out = cv2.VideoWriter(out_path, cv2.VideoWriter_fourcc(*'mp4v'), fps, (w, h))
    for idx in tqdm(order, desc="Writing"):
        out.write(frames[idx])
    out.release()



if __name__ == "__main__":
    print("🎬 Extracting frames...")
    total = extract_frames(VIDEO_PATH, FRAME_DIR)
    print(f"Extracted {total} frames.")

    frames = [cv2.imread(os.path.join(FRAME_DIR, f"frame_{i:03d}.jpg")) for i in range(total)]
    gray_frames = [cv2.cvtColor(f, cv2.COLOR_BGR2GRAY) for f in frames]

    print("Computing similarity matrix...")
    sim = compute_similarity_matrix(gray_frames)

    print("Reconstructing order...")
    order = reconstruct_order(sim)

    print("Writing final unjumbled video...")
    write_video(frames, order, OUTPUT_VIDEO, FPS)

    print(f"Done! Saved as {OUTPUT_VIDEO}")
