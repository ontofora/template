"""Write an example of each project into a folder, in place of what it held of them."""

import shutil
import sys
import tempfile
from pathlib import Path

import project


def main(folder: Path) -> None:
    """Render each example into `folder`."""
    with tempfile.TemporaryDirectory() as temporary:
        project.isolate(Path(temporary))
        template = project.copy_template(Path(temporary) / "template")
        for name, layers in project.EXAMPLES.items():
            shutil.rmtree(folder / name, ignore_errors=True)
            project.render(template, folder / name, *layers)
        project.add(template, folder / "demo-ws", "py-pkg", "core")
        project.add(template, folder / "demo-ws", "py-api", "service")
    # Copier's record names the temporary copy, so it would differ each time.
    for record in folder.rglob(".copier-answers.yml"):
        record.unlink()


if __name__ == "__main__":
    main(Path(sys.argv[1]).resolve())
