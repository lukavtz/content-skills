# Hero source

`../hero.png` is the raster background only. All text on the hero is composited
after generation with ImageMagick, using Segoe UI for the headline
(`C:/Windows/Fonts/segoeuib.ttf`) and Consolas for the monospace line.

Regeneration command skeleton:

```sh
magick <base> -resize 1600x533^ -gravity center -extent 1600x533 ... -gravity northwest -font C:/Windows/Fonts/segoeuib.ttf ...
```

The finished PNG was quantised to 256 colours, which brings it to 132 KB.
The generation prompt and parameters are in `hero-prompt.txt`.
