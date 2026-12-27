# look closer

![the film](images/film.webp)

I made a font out of real places. Every letter is a lake, a river, a reef, a glacier, or a forest, seen from space.

![the alphabet](images/alphabet.jpg)

## Get it

![made of places](images/type.png)

- [Look Closer](fonts/LookCloser.ttf): plain shapes, works everywhere, any color
- [Look Closer Photo](fonts/LookCloserPhoto.ttf): the actual satellite photos, best on a Mac or in a browser

Download, double click, install. It has A to Z and a period. Double letters use two different places, so "look" gets two different o's.

[Watch the full film](look-closer.mp4), sound on.

## Where the letters are

Click one to go see it.

| | place | what it is |
|:-:|---|---|
| A | [Lake Guakhmaz, Azerbaijan](https://www.google.com/maps/@40.664,47.11,30000m/data=!3m1!1e3) | lake |
| B | [Holla Bend, Arkansas River, USA](https://www.google.com/maps/@35.1448,-93.0546,30000m/data=!3m1!1e3) | old river bends |
| C | [Potomac River, Maryland, USA](https://www.google.com/maps/@38.448,-77.224,30000m/data=!3m1!1e3) | river |
| D | [Nukuoro Atoll, Micronesia](https://www.google.com/maps/@3.848,154.932,30000m/data=!3m1!1e3) | reef, turned on its side |
| E | [Bellona Plateau, Coral Sea](https://www.google.com/maps/@-20.6,158.3,30000m/data=!3m1!1e3) | bloom of stirred-up sand |
|  | [Wrangell, Alaska, USA](https://www.google.com/maps/@56.192,-132.024,30000m/data=!3m1!1e3) | fjords |
|  | [Westfjords, Iceland](https://www.google.com/maps/@65.92,-23.6,30000m/data=!3m1!1e3) | land between fjords |
| F | [La Primavera, Colombia](https://www.google.com/maps/@5.4494,-69.7992,30000m/data=!3m1!1e3) | forest along a stream |
| G | [Fonte Boa, Amazon River, Brazil](https://www.google.com/maps/@-2.4419,-66.21,30000m/data=!3m1!1e3) | river |
| H | [Portland Inlet, Alaska and British Columbia](https://www.google.com/maps/@55.01,-130.15,30000m/data=!3m1!1e3) | fjords |
| I | [Conesus Lake, New York, USA](https://www.google.com/maps/@42.7864,-77.7161,30000m/data=!3m1!1e3) | lake |
| J | [Great Barrier Reef, Australia](https://www.google.com/maps/@-18.3487,146.8476,30000m/data=!3m1!1e3) | reef |
| K | [Albemarle Sound, North Carolina, USA](https://www.google.com/maps/@35.968,-76.105,30000m/data=!3m1!1e3) | inlets |
| L | [Lake Teletskoye, Russia](https://www.google.com/maps/@51.656,87.6,30000m/data=!3m1!1e3) | lake |
|  | [Upper Arrow Lake, Canada](https://www.google.com/maps/@50.756,-117.9,30000m/data=!3m1!1e3) | lake |
| M | [Tian Shan, Kyrgyzstan](https://www.google.com/maps/@42.1212,80.0456,30000m/data=!3m1!1e3) | glaciers |
| N | [Shenandoah River, Virginia, USA](https://www.google.com/maps/@38.7725,-78.4045,30000m/data=!3m1!1e3) | river |
| O | [Manicouagan, Canada](https://www.google.com/maps/@51.378,-68.674,30000m/data=!3m1!1e3) | frozen crater lake |
|  | [Nukuoro Atoll, Micronesia](https://www.google.com/maps/@3.848,154.932,30000m/data=!3m1!1e3) | reef |
|  | [Mount Taranaki, New Zealand](https://www.google.com/maps/@-39.297,174.064,30000m/data=!3m1!1e3) | forest around a volcano |
| P | [Mackenzie River, Canada](https://www.google.com/maps/@68.2151,-134.3876,30000m/data=!3m1!1e3) | river and an old bend |
| Q | [Egmont National Park, New Zealand](https://www.google.com/maps/@-39.27,174.03,30000m/data=!3m1!1e3) | the same forest, with its tail |
| R | [Colorado River, Utah, USA](https://www.google.com/maps/@38.44,-109.749,30000m/data=!3m1!1e3) | canyon river |
|  | [Lago Futalaufquen, Argentina](https://www.google.com/maps/@-42.83,-71.65,30000m/data=!3m1!1e3) | lake |
| S | [Mackenzie River, Canada](https://www.google.com/maps/@68.417,-134.143,30000m/data=!3m1!1e3) | river |
| T | [Liwa, United Arab Emirates](https://www.google.com/maps/@23.175,53.798,30000m/data=!3m1!1e3) | farms in the desert |
| U | [Southeast Greenland](https://www.google.com/maps/@62.648,-42.246,30000m/data=!3m1!1e3) | island |
| V | [Cellina and Meduna, Italy](https://www.google.com/maps/@46.1115,12.7574,30000m/data=!3m1!1e3) | gravel rivers |
| W | [Ponoy River, Russia](https://www.google.com/maps/@67.0364,40.3387,30000m/data=!3m1!1e3) | river |
| X | [Sermersooq, Greenland](https://www.google.com/maps/@66.6181,-36.3683,30000m/data=!3m1!1e3) | glaciers |
| Y | [Lake Como, Italy](https://www.google.com/maps/@45.991,9.312,30000m/data=!3m1!1e3) | lake |
| Z | [Mohammed Boudiaf, Algeria](https://www.google.com/maps/@34.9887,4.3891,30000m/data=!3m1!1e3) | folded rock |
| . | [Crater Lake, Oregon, USA](https://www.google.com/maps/@42.936,-122.101,30000m/data=!3m1!1e3) | crater lake |

## Build it yourself

```
pip install fonttools brotli opencv-python numpy pillow
python build.py
```

`letters/` has every photo and its cut-out. Swap in your own places and you get your own font.

Made with Opus 5.6. It searched 30,000 water shapes from around the world to find the ones that look like letters. Some came from NASA's [Your Name in Landsat](https://science.nasa.gov/specials/your-name-in-landsat/). Photo sources are in [CREDITS.md](CREDITS.md).
