**Technologies Used**

Python Virtual Environment — for isolated dependency management
NumPy — for efficient numerical and array operations
OpenCV — for reading, displaying, and writing video frames
tqdm — to visualize progress of time-consuming loops
scikit-image — to compute the Structural Similarity Index (SSIM) between frames
compute_similarity_metric — custom function to calculate frame similarity

**Project Files**

task_tecdia.py: Extracts, analyzes, and unjumbles frames, then saves them into an output folder
task__tecdia.py: Converts the ordered frames from the output folder back into a single video file

**Installation & Usage**

1️.Clone the repository
  git clone https://github.com/Riddhi220205/Unjumbled.git
  cd Unjumbled

2️. Create and activate a virtual environment
  python -m venv venv
  venv\Scripts\activate       (On Windows)
  source venv/bin/activate    (On macOS/Linux)

️3. Install dependencies
  pip install numpy opencv-python tqdm scikit-image

4. Run the scripts
  (# Step 1: Unjumble and store frames)
  python task_tecdia.py

  (# Step 2: Recreate the video from ordered frames)
  python task__tecdia.py
   Note: The input video contains 300 frames (30 fps × 10 seconds).

