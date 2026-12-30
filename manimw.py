#!/usr/bin/env python3
# WARNING: File parzialmente vibe-coded ;)
import argparse
import os
import re
import subprocess
import shutil
import inspect
import importlib.util
from datetime import datetime
from pathlib import Path

class Fore:
    RED = "\033[31m"
    YELLOW = "\033[33m"
    GREEN = "\033[32m"
    BLUE = "\033[34m"

class Style:
    RESET_ALL = "\033[0m"

RATEOS = {
    "16:9": "1920,1080", # Default
    "16:10": "1920,1200", # Theatres
    "9:16": "1080,1920" # Smartphones
}

# Mapping Manim quality flags to folder names used in the media directory
# The prefix of the folder names is given by the height of the resolution chosen
QUALITY_MAP = {
    "l": "p15",
    "m": "p30",
    "h": "p60"
}

LOG_LEVELS = {
    "ERROR": Fore.RED,
    "WARNING": Fore.YELLOW,
    "SUCCESS": Fore.GREEN,
    "INFO": Fore.BLUE
}

def fatal(msg):
    log("ERROR", msg)
    raise SystemError()

def log(level, msg):
    print(f"{datetime.now().strftime("%H:%M:%S:%f")} [{LOG_LEVELS[level]}{str.upper(level)}{Style.RESET_ALL}] {msg}")

def get_scene_classes(file_path):
    """
    Parses a python file and returns a list of class names 
    that likely inherit from Manim's Scene.
    """
    scenes = []
    with open(file_path, "r") as f:
        content = f.read()
        # Look for 'class Name(Scene)' (or, generally, a class wich inherits from a class whose name contains "Scene")
        # This is a simple regex approach to avoid complex imports
        matches = re.findall(r"class\s+(\w+)\s*\((?:\w*Scene\w*)\)", content)
        for m in matches:
            scenes.append(m)
    return scenes

def has_sections(file_path):
    """Checks if the file contains any section definitions."""
    with open(file_path, "r") as f:
        return "self.next_section(" in f.read()

ANSI_RE = re.compile(r"\x1b\[[0-9;?]*[A-Za-z]")
BOX_RE = re.compile(r"[│╭╮╰╯─❱]")
# Last line of a traceback: "OSError: ...", "manim.x.FooException: ...", "KeyboardInterrupt"
EXC_RE = re.compile(r"^[\w.]*(?:Error|Exception|Exit|Interrupt)\b(?::|$)")
FRAME_RE = re.compile(r"(\S+\.py):(\d+)")
SRC_RE = re.compile(r"(?:^|/)src/")  # your scenes live in src/; everything else is a library
MAX_MESSAGE = 400

FAILED = []  # scene names that failed to render, for the final summary

def explain_failure(stderr: str, assets_dir: Path = Path("assets")) -> list[str]:
    """
    Boils Manim's (long, boxed) traceback down to a few lines:
    where in *your* code it failed, the failing line, and the error message.
    Adds a hint for the most common mistake (image/asset not found).
    """
    raw = [ANSI_RE.sub("", l) for l in stderr.splitlines()]
    lines = [" ".join(BOX_RE.sub(" ", l).split()) for l in raw]  # no box drawing, no extra spaces

    out = []

    # 1. Innermost frame that is not a library (= your scene code)
    frame = None
    for i, l in enumerate(lines):
        m = FRAME_RE.search(l)
        if m and SRC_RE.search(m.group(1)):
            frame = (i, m.group(1), m.group(2))
    if frame:
        i, path, lineno = frame
        if "/src/" in path:
            path = path[path.rfind("/src/") + 1:]
        out.append(f"at {path}:{lineno}")
        # the line Manim marks with ❱ inside that frame
        for j in range(i + 1, len(lines)):
            if FRAME_RE.search(lines[j]) or EXC_RE.match(lines[j]):
                break
            if "❱" in raw[j]:
                out.append(re.sub(r"^\d+\s*", "", lines[j]))
                break

    # 2. The error itself: from the last "XxxError:" line to the end
    idx = next((i for i in range(len(lines) - 1, -1, -1) if EXC_RE.match(lines[i])), None)
    if idx is None:  # not a Python traceback (uv failure, crash...): show the tail
        tail = [l for l in lines if l][-5:]
        return out + tail
    message = " ".join(l for l in lines[idx:] if l)

    # 3. Asset not found: say exactly what to write instead
    m = re.search(r"could not find (\S+) at either", message)
    if m:
        name = m.group(1)
        in_repo = sorted(assets_dir.glob(name + "*"))
        out.append(f"File not found: {name}")
        if in_repo:
            out.append(f'It exists in this repo\'s assets/: use "assets/{name}"')
        else:
            out.append(
                f'Not in this repo\'s assets/ nor in the shared assets/. Repo files are loaded as "assets/{name}", shared ones as "{name}"'
            )
        return out

    if len(message) > MAX_MESSAGE:
        message = message[:MAX_MESSAGE] + "..."
    return out + [message]

def run_manim(source_path: Path, scene_name: str, args):
    """Handles the heavy lifting for a single scene."""
    # Check for sections logic
    use_sections = has_sections(source_path)
    
    res_args = [ 
        "-r", RATEOS.get(args.ratio, RATEOS.get("16:9")),
        f"-q{args.quality}"
    ]
    
    if use_sections:
        res_args.append("--save_sections")

    preview_flag = "-p" if not args.all else ""
    cmd = ["uv", "run", "manim", preview_flag] + res_args + [str(source_path), scene_name]
    
    print() # new line
    log("INFO", f"Rendering '{scene_name}' from '{source_path.name}' {'(with sections)' if use_sections else ''}...")
    # COLUMNS: stop rich from wrapping long paths, so the error can be parsed reliably
    env = {**os.environ, "COLUMNS": "400"}
    result = subprocess.run([c for c in cmd if c], capture_output=True, text=True, errors="replace", env=env)

    if result.returncode == 0:
        cwd = Path.cwd()
        try:
            rel_parts = list(source_path.parent.parts)
            if rel_parts and rel_parts[0] == "src":
                rel_parts.pop(0)
            export_dir = cwd / "exports" / Path(*rel_parts)
        except ValueError:
            export_dir = cwd / "exports"
            
        export_dir.mkdir(parents=True, exist_ok=True)

        media_dir = cwd / "media"
        
        # 1. Handle Sections if they were generated
        if use_sections:
            width, height = RATEOS[args.ratio].split(",")
            # Path: media/videos/<filename_stem>/<quality_folder>/sections/
            quality_folder = height + QUALITY_MAP[args.quality]
            section_src = media_dir / "videos" / source_path.stem / quality_folder / "sections"
            if section_src.exists():
                dest_sec_dir = export_dir / scene_name
                if dest_sec_dir.exists():
                    shutil.rmtree(dest_sec_dir)
                
                # Move the entire sections folder to exports/<SceneName>/
                shutil.move(str(section_src), str(dest_sec_dir))
                log("SUCCESS", f"Saved sections to: {dest_sec_dir}")
                return
        
        # Move the latest file matching the extension
        media_dir = cwd / "media"
        candidates_ext = [ ".png", ".mp4" ]
        candidates: list[Path] = []
        for ext in candidates_ext:
            candidates.extend(media_dir.glob(f"**/*{ext}"))
        
        found_files = sorted(
            [f for f in candidates],
            key=lambda x: x.stat().st_mtime, 
            reverse=True
        )

        if found_files:
            latest_file = found_files[0]
            dest_path = export_dir / f"{scene_name}{latest_file.suffix}"
            shutil.move(str(latest_file), str(dest_path))
            log("SUCCESS", f"Saved to: {dest_path}")
    else:
        FAILED.append(scene_name)
        log("ERROR", f"Error rendering '{scene_name}'")
        if args.verbose:
            print(result.stderr)
        else:
            for line in explain_failure(result.stderr):
                log("ERROR", f"  {line}")

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("file", nargs="?", help="Path to the manim .py file")
    parser.add_argument("scene", nargs="?", help="Specific Scene class")
    parser.add_argument("-a", "--all", action="store_true", help="Compile everything in src/")
    parser.add_argument("-r", "--ratio", choices=RATEOS.keys(), default="16:9")
    parser.add_argument("-q", "--quality", default="m", choices=QUALITY_MAP.keys(), help=r"Choose the quality of the rendering {l: low, m: medium, h: high}")
    parser.add_argument("-m", "--media", action="store_true", default=False, help="Choose to keep media/ folder (default: False)")
    parser.add_argument("-v", "--verbose", action="store_true", default=False, help="On errors, print Manim's full traceback instead of a short summary")
    args = parser.parse_args()
    
    if args.all:
        src_dir = Path("src")
        if not src_dir.exists():
            print("Error: 'src' directory not found.")
            return

        # Previous exports cleanup
        if Path("exports").exists():
            shutil.rmtree("exports")
            log("WARNING", "Previous exports removed.")
        
        py_files = list(src_dir.glob("**/*.py"))
        for py_file in py_files:
            # Skip dunder files
            if py_file.name.startswith("__"): continue
            
            scenes = get_scene_classes(py_file)

            for scene in scenes:
                run_manim(py_file, scene, args)
        
    elif args.file:
        scene = args.scene if args.scene else get_scene_classes(Path(args.file))[0]
        run_manim(Path(args.file), scene, args)
    else:
        fatal("Please provide a file or use --all")

    if FAILED:
        print()
        log("ERROR", f"{len(FAILED)} scene(s) failed: {', '.join(FAILED)}" + ("" if args.verbose else "  (use -v for the full traceback)"))

    # Final cleanup
    if Path("media").exists() and not args.media:
        shutil.rmtree("media")
        log("INFO", "Media folder cleared.")

if __name__ == "__main__":
    main()
