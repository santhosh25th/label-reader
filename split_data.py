import random, shutil
from pathlib import Path

images = sorted(Path("dataset/images").glob("*.jpg"))
labels = Path("dataset/labels")
split = Path("dataset/split")
shutil.rmtree(split, ignore_errors=True)  # rebuild from scratch each time

good = [i for i in images if (labels / f"{i.stem}.txt").exists()]
for i in images:
    if i not in good:
        print("No label, left out:", i.name)

random.seed(42)  # same split every run
random.shuffle(good)
cut = int(len(good) * 0.8)

for name, files in [("train", good[:cut]), ("val", good[cut:])]:
    (split / "images" / name).mkdir(parents=True)
    (split / "labels" / name).mkdir(parents=True)
    for img in files:
        shutil.copy(img, split / "images" / name)
        shutil.copy(labels / f"{img.stem}.txt", split / "labels" / name)
    print(name, len(files))

Path("data.yaml").write_text(
    f'path: "{split.resolve().as_posix()}"\n'
    "train: images/train\nval: images/val\nnames:\n  0: nameplate\n"
)