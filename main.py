"""I Was Trying to Save Him -- a guilty-dog Christmas rescue that fools nobody.

The picture this program ships is one frozen, incriminating second. A golden
retriever in a crooked Santa hat has been caught on top of the Christmas
table, and instead of fleeing he has chosen the boldest possible alibi:
emergency medicine. Both front paws, slick with gravy, are pressed into the
ribcage of a completely bare turkey skeleton, mid-compression, as if chest
pumps could undo dinner. One drumstick bone is tucked behind his ear like a
paramedic's pencil. His eyes are enormous, round and shining with rehearsed
innocence, locked straight onto whoever just walked in.

Around the patient, the evidence refuses to cooperate with the story. The
tablecloth is dragged sideways, side dishes are overturned, mashed-potato
pawprints march across the tabletop toward the bird, and the rest of the
feast is scattered like a crime scene that also happens to smell of sage.
That contrast is the whole joke: the pose says heroic rescuer, while every
other detail -- the gravy, the bone, the footprints, the skeleton itself --
says the rescuer is also the reason a rescue is needed. The title line the
dog would offer if he could talk is the entry's name: I was trying to save
him. Nobody in the room believes it, least of all the turkey.

Technically this entry is deliberately plain. The artwork lives beside this
file as entry.png, a real binary shipped in the repository rather than text
hidden inside the source. When the grader runs the program, main() finds
that PNG through __file__ (so the working directory does not matter), reads
its bytes, and writes them unchanged to entry.png inside the directory named
by MAKEFUN_OUTPUT_DIR. If that environment variable is absent -- a human
running the file by hand, say -- it falls back to the current directory so
the picture still lands somewhere sensible. No network, no third-party
libraries, nothing but the standard library: the comedy is in the image,
and the code's only job is to deliver it intact, byte for byte, every run.
"""

import os
from pathlib import Path


def main() -> None:
    """Copy the shipped entry.png into the output directory, unchanged."""
    source = Path(__file__).resolve().parent / "entry.png"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or Path.cwd())
    output_dir.mkdir(parents=True, exist_ok=True)
    data = source.read_bytes()
    # Refuse to ship anything that is not a whole PNG: the eight-byte
    # signature up front and the IEND trailer at the tail. A truncated or
    # swapped file should fail loudly here, not silently in front of a judge.
    png_signature = b"\x89PNG\r\n\x1a\n"
    if not data.startswith(png_signature) or b"IEND" not in data[-16:]:
        raise ValueError(f"{source} is not a complete PNG file")
    if len(data) > 1_048_576:
        raise ValueError(f"{source} is {len(data)} bytes, over the 1 MiB gate")
    (output_dir / "entry.png").write_bytes(data)
    print(f"wrote {output_dir / 'entry.png'} ({len(data)} bytes, PNG verified)")


if __name__ == "__main__":
    main()
