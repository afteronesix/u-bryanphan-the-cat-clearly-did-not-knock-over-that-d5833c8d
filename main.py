"""Square picture: cat beside a knocked-over coffee mug, total innocence.

Candidates weighed:
1. Flat cartoon cat + mug - clean but generic against photo entries.
2. Cat mid-swat with motion blur - funny, but the brief wants calm denial, not action.
3. Winner (bundled entry.png): photoreal orange tabby sitting upright, huge wide
   innocent eyes to camera, one paw raised mid-explanation, coffee on the other paw,
   toppled blue mug and glossy spill in the foreground - joke reads at thumbnail size.
"""
import os
import shutil


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    if not os.path.exists(src):
        src = os.path.join(os.getcwd(), "entry.png")
    assert os.path.getsize(src) <= 1_048_576, os.path.getsize(src)
    with open(src, "rb") as f:
        head = f.read(24)
    assert head[:8] == b"\x89PNG\r\n\x1a\n"
    width = int.from_bytes(head[16:20], "big")
    height = int.from_bytes(head[20:24], "big")
    assert width <= 1024 and height <= 1024, (width, height)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    shutil.copyfile(src, os.path.join(out, "entry.png"))


if __name__ == "__main__":
    main()
