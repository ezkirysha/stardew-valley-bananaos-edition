# 🍌 Stardew Valley — BananaOS Edition v1.0 Lite

![BananaOS Edition Lite cover](assets/cover.png)

![Version](https://img.shields.io/badge/release-v1.0-green)
![Upstream](https://img.shields.io/badge/SV3DS-0.1.226-blue)
![Device](https://img.shields.io/badge/tested-RG%20DS%20Plus-orange)

**An unofficial fan adaptation of SV3DS for Anbernic RG DS Plus running BananaOS / Peel 3DS.**

[Русская версия](docs/README_RU.md) · [Installation](docs/INSTALL_EN.md) · [Установка](docs/INSTALL_RU.md) · [Credits](docs/CREDITS.md) · [Changelog](CHANGELOG.md)

## Overview

Lite lets you build a `.3ds` image locally using the original SV3DS CIA and game files from your own licensed PC copy of Stardew Valley. The adaptation has been tested on an RG DS Plus with Peel 3DS.

> **Important:** This repository contains the adaptation tools and documentation, not the original game, a full upstream CIA, a built ROM, or commercial game assets. A licensed copy of Stardew Valley for PC is required.

## Features

| Feature | Status |
| --- | --- |
| `.3ds` output for Peel 3DS | Supported |
| Russian language | Tested |
| Music and sound effects | Tested |
| Save and load | Tested |
| NameFix (player, farm, favorite thing) | Tested |
| DSP AutoSetup | Tested |
| NoUpdate (disables in-app update check) | Tested |
| User-provided PC Content conversion | Tested |

## Quick start

1. Download `BananaOS_Lite_v1.0_Builder.zip` from this repository's **Releases** section, or use the files in [builder/](builder/).
2. Download `sdv3ds.cia` from [SV3DS v0.1.226](https://github.com/gonzalo-araoz/SV3DS-releases/releases/tag/v0.1.226) and install [Python 3.9 or newer](https://www.python.org/downloads/).
3. Extract the builder and drag the CIA onto `build.bat` (Windows). The output is `Stardew_Valley_BananaOS_v1.0_Lite.3ds`. On other platforms use `python3 build_lite.py /path/to/sdv3ds.cia`.
4. Copy the output to the console's `roms/3ds/` directory (create the `3ds` folder inside `roms` if missing).
5. Copy the entire `Content` directory from your own PC installation of Stardew Valley 1.6 to:

   ```text
   peel/save/Azahar/sdmc/3ds/sdv3ds/Content/
   ```

   **First-time setup:** If `sdmc` already exists but the `3ds` or `sdv3ds` folders are missing, create them manually: create `3ds` inside `sdmc`, then `sdv3ds` inside `3ds`. Copy the complete PC `Content` folder into `sdv3ds`. Use the exact spelling and letter case. If `sdmc` itself is missing, initialize Peel first and check its actual virtual SD-card location before proceeding.

6. Launch the game, choose your language and enable audio conversion. Allow the initial conversion to finish.

For the full procedure and troubleshooting see [Installation in English](docs/INSTALL_EN.md) / [Установка на русском](docs/INSTALL_RU.md).

## NameFix

Edit `sdmc/3ds/sdv3ds/names.txt` in UTF-8. Each line is a separate field:

```text
Player
Banana
Music
```

The file is created automatically if missing. Restart the game and select each corresponding field when creating a character. This does not rename existing saves.

## Known limitations

- Exit through the Peel menu after saving. The in-game exit option may leave a black screen.
- The initial resource conversion can take time; audio conversion may continue during gameplay.
- The system keyboard is not replaced; names are configured using a text file.
- NoUpdate disables the port's in-app update check. Future upstream releases require a compatible adaptation.
- Tested on the RG DS Plus / BananaOS / Peel 3DS configuration; other devices and emulator versions are not certified.

## Credits

- **Eric Barone (ConcernedApe)** — original Stardew Valley.
- **[Gonzalo Araoz (Gonza)](https://github.com/gonzalo-araoz)** — creator and lead developer of SV3DS.
- **CrisPH7** — control layout and testing.
- **jsj9605222-ux** — Korean translation.
- **ezkirysha** — BananaOS / Peel 3DS adaptation.
- **ChatGPT (OpenAI)** — technical assistance.

Special thanks to the SV3DS contributors. Please visit the [original SV3DS project](https://github.com/gonzalo-araoz/SV3DS-releases) and [its releases](https://github.com/gonzalo-araoz/SV3DS-releases/releases).

## Rights and support

This is an unofficial fan adaptation, not affiliated with or endorsed by ConcernedApe, Nintendo or the upstream developers. See [DISCLAIMER.md](DISCLAIMER.md) for rights and distribution notes. Please report adaptation-specific issues in this repository rather than upstream.
