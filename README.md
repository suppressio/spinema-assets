🌐 **English** | [Italiano](README.it.md)

# Spinema assets

The images and animations of [Spinema](https://github.com/suppressio/spinema): the
loading loops a player shows after a jump in the movie, and the tray icon.

Built from scratch with Python scripts (Blender for the loops, Pillow for the
icon): no images, no external fonts, nothing of anyone else's, so they can be
shipped with the program.

| Script | What | Output |
|---|---|---|
| `loader_retrowave.py` | a neon grid running to the horizon, a holographic disc rising on it like the sun, a loading bar of equalizer bars jumping to the beat, "LOADING" (4 s) | 1920x1080, or side-by-side 3D 3840x1080 with `--sbs` |
| `loader_simple.py` | a disc seen from above, a spinning arc, "LOADING..." (2 s) | 1920x1080 |
| `icon_tray.py` | the retrowave loader's holographic disc, cut by the stripes of a retrowave sun, with a thin dark outline for light panels; plain at 16 px, where the stripes would blur | `spinema.png` (256 px) and `spinema.ico` (16 to 256 px) |

Every motion of the loops is a whole number of turns or cycles per loop: the
loop has no seam. Animation uses drivers on the frame number, not keyframes
(stable across Blender versions; written for Blender 5).

## Render

```console
blender -b -P loader_retrowave.py -- retrowave.mp4 --sbs
blender -b -P loader_retrowave.py -- retrowave-2d.mp4
blender -b -P loader_simple.py -- simple.mp4
python3 icon_tray.py icons/
```

The program ships the loops as `loaders/retrowave.mp4` (the side-by-side one: 3D
movies show it in 3D, 2D movies its left eye) and `loaders/simple.mp4`, chosen
with `--loader retrowave` (the default) or `--loader simple`. The tray uses
`spinema.png` on Linux and `spinema.ico` on Windows, and colours it by state at
run time (grey when Spinema is stopped, a dot for the disc).

To look at a loop or change it: open Blender, Scripting tab, open the script,
Run Script, then look through the camera (Numpad 0) and play (Space).

## License

[MIT](LICENSE), like the program.
