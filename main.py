#!/usr/bin/env python3
"""Write the instant-noodle upgrade sentence to entry.txt.

Output directory: $MAKEFUN_OUTPUT_DIR if set and non-empty, otherwise
/output. The write is atomic: a temp file in the same directory is
fsynced, chmodded 0644, then os.replace()d onto entry.txt, and the
directory is fsynced so the rename itself is durable. Stdlib only.
"""

import os
import tempfile

LINE = (
    "Bloom the seasoning packet in foaming butter before the water "
    "goes in, and the broth turns silky, toasty and deep, like a "
    "ramen shop hid in the packet."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.txt")

    fd, tmp_path = tempfile.mkstemp(dir=output_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as tmp:
            tmp.write(LINE + "\n")
            tmp.flush()
            os.fsync(tmp.fileno())
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, target)
        dir_fd = os.open(output_dir, os.O_RDONLY)
        try:
            os.fsync(dir_fd)
        finally:
            os.close(dir_fd)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
