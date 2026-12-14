"""Join the train and test renders, in capture order, into one video.

Run after render.py:  python make_video.py /kaggle/working/output/train
Needs ffmpeg.
"""
import os
import shutil
import subprocess
import sys
import tempfile

HOLD = 8  # train.py --eval holds out every 8th image

model = sys.argv[1]
train_dir = os.path.join(model, "train", "ours_7000", "renders")
test_dir = os.path.join(model, "test", "ours_7000", "renders")
train, test = sorted(os.listdir(train_dir)), sorted(os.listdir(test_dir))
train_it, test_it = iter(train), iter(test)

with tempfile.TemporaryDirectory() as frames:
    for i in range(len(train) + len(test)):
        if i % HOLD == 0:
            src = os.path.join(test_dir, next(test_it))
        else:
            src = os.path.join(train_dir, next(train_it))
        shutil.copy(src, os.path.join(frames, f"{i:05d}.png"))
    subprocess.run(
        ["ffmpeg", "-y", "-framerate", "15", "-i", os.path.join(frames, "%05d.png"),
         "-vf", "crop=trunc(iw/2)*2:trunc(ih/2)*2",
         "-c:v", "libx264", "-crf", "22", "-pix_fmt", "yuv420p", "render_video.mp4"],
        check=True,
    )
