🌐 [English](README.md) | **Italiano**

# Spinema assets

Le immagini e le animazioni di [Spinema](https://github.com/suppressio/spinema): i
loop di caricamento che un player mostra dopo un salto nel film, e l'icona della tray.

Fatte da zero con script Python (Blender per i loop, Pillow per l'icona): niente
immagini, niente font esterni, niente di altri, così possono essere distribuite
insieme al programma.

| Script | Cosa | Output |
|---|---|---|
| `loader_retrowave.py` | una griglia al neon che corre verso l'orizzonte, un disco olografico che ci sorge sopra come il sole, una barra di caricamento fatta di barre di equalizzatore che saltano a tempo, "LOADING" (4 s) | 1920x1080, oppure 3D side-by-side 3840x1080 con `--sbs` |
| `loader_simple.py` | un disco visto dall'alto, un arco che gira, "LOADING..." (2 s) | 1920x1080 |
| `icon_tray.py` | il disco olografico del loader retrowave, tagliato dalle righe di un sole retrowave, con un bordo scuro sottile per i pannelli chiari; pieno a 16 px, dove le righe si impasterebbero | `spinema.png` (256 px) e `spinema.ico` (da 16 a 256 px) |

Ogni movimento dei loop fa un numero intero di giri o di cicli per loop: il loop
non ha giunture. L'animazione usa driver sul numero di fotogramma, non keyframe
(stabili tra le versioni di Blender; scritto per Blender 5).

## Render

```console
blender -b -P loader_retrowave.py -- retrowave.mp4 --sbs
blender -b -P loader_retrowave.py -- retrowave-2d.mp4
blender -b -P loader_simple.py -- simple.mp4
python3 icon_tray.py icons/
```

Il programma distribuisce i loop come `loaders/retrowave.mp4` (quello side-by-side:
i film 3D lo mostrano in 3D, quelli 2D il suo occhio sinistro) e `loaders/simple.mp4`,
scelti con `--loader retrowave` (il default) o `--loader simple`. La tray usa
`spinema.png` su Linux e `spinema.ico` su Windows, e la colora secondo lo stato
mentre gira (grigia quando Spinema è fermo, un pallino per il disco).

Per guardare un loop o modificarlo: apri Blender, scheda Scripting, apri lo script,
Run Script, poi guarda dalla camera (tastierino 0) e avvia la riproduzione (Spazio).

## Licenza

[MIT](LICENSE), come il programma.
