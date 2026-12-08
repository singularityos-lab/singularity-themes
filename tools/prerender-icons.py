#!/usr/bin/env python3
import argparse
import os
import subprocess


def install_path(path):
    if "MESON_INSTALL_DESTDIR_PREFIX" not in os.environ:
        return os.path.abspath(path)
    if os.path.isabs(path):
        return os.environ.get("DESTDIR", "") + path
    return os.path.join(os.environ["MESON_INSTALL_DESTDIR_PREFIX"], path)


def main():
    parser = argparse.ArgumentParser(description="Render the color icons of the Singularity themes to PNG at fixed sizes.")
    parser.add_argument("renderer", help="sit-render-theme-icons")
    parser.add_argument("icons", help="installed icons directory")
    parser.add_argument("theme", help="base theme name")
    args = parser.parse_args()
    icons = install_path(args.icons)
    themes = [os.path.join(icons, args.theme)]
    prefix = args.theme + "-"
    for name in sorted(os.listdir(icons)):
        path = os.path.join(icons, name)
        if name.startswith(prefix) and os.path.isfile(os.path.join(path, "index.theme")):
            themes.append(path)
    subprocess.run([args.renderer, "--quiet"] + themes, check=True)


if __name__ == "__main__":
    main()
