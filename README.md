# Custom cursors

Simple python script to convert .png to .cur for 64x64 image files, placing the hotspot at the centre.

Uses pillow

Includes some bad icons which I drew

Apply these in Settings > Accessibility > Mouse pointers and touch > Customize pointer image on windows

## Usage

Add or replace files in `input_png/` with 64x64 .png files and then run `main.py`.

```bash
python3 -m pip install pillow
python3 main.py
```