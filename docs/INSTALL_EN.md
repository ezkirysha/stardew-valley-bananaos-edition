# Installation — Lite v1.0

## Requirements

- RG DS Plus with BananaOS and Peel 3DS (tested configuration).
- Python 3.9+ (standard library only).
- The exact upstream [`sdv3ds.cia` v0.1.226](https://github.com/gonzalo-araoz/SV3DS-releases/releases/tag/v0.1.226).
- Your own PC copy of Stardew Valley 1.6 and its complete `Content` folder.
- Free storage for both the original and converted resources. Back up the `sdv3ds` folder and saves before making changes.

## Build locally

1. Download the Lite builder from Releases and extract the ZIP.
2. Drag the original CIA onto `build.bat` on Windows, or run:

   ```sh
   python build_lite.py "sdv3ds.cia"
   ```

   On Linux/macOS, use `python3` if needed.

3. After `SUCCESS`, copy `Stardew_Valley_BananaOS_v1.0_Lite.3ds` to `roms/3ds/` on the console (create the `3ds` folder inside `roms` if missing). The original CIA is not modified. The script refuses mismatched input or an existing output.

## Install game resources

Close Peel.

**First-time setup:** If `sdmc` already exists but the `3ds` or `sdv3ds` folders are missing, create them manually: create `3ds` inside `sdmc`, then `sdv3ds` inside `3ds`. Copy the complete PC `Content` folder into `sdv3ds`. Use the exact spelling and letter case. If `sdmc` itself is missing, initialize Peel first and check its actual virtual SD-card location before proceeding.

The resulting virtual SD-card layout should be:

```text
peel/save/Azahar/sdmc/
├── Nintendo 3DS/
└── 3ds/
    └── sdv3ds/
        └── Content/
            ├── Characters/
            ├── Data/
            ├── Maps/
            └── ...
```

On the tested BananaOS configuration the Linux path is `/data/peel/save/Azahar/sdmc/3ds/sdv3ds/Content/`. Do not rename or delete `Nintendo 3DS`. Avoid accidentally nesting `Content/Content`.

Launch the ROM, choose the language, enable audio conversion and let the initial conversion complete. Some audio conversion may continue during gameplay. Do not remove the original Content folder during setup.

## Configure character names

After the first launch, edit `sdmc/3ds/sdv3ds/names.txt` using UTF-8 (without BOM):

```text
Player
Banana
Music
```

Line 1 is the player name, line 2 the farm name, line 3 the favorite thing. Use at most 15 UTF-8 bytes per field (15 ASCII characters or up to 7 Cyrillic letters). Restart and select the corresponding fields in character creation. Existing saves are not renamed.

## Troubleshooting

- Missing game files: verify the exact virtual SD path and folder nesting.
- No sound: check that audio conversion is enabled and that `sdmc/3ds/dspfirm.cdc` exists. On Peel an empty file with that exact name is sufficient; avoid `.txt` extensions.
- Wrong CIA: obtain the exact v0.1.226 release; do not bypass the SHA-256 checks.
- Exit: save in-game first, then close using the Peel menu.
- Report errors with the ROM version, device/emulator version, `last.log`, and `setup_mem.log` if available. Remove personal data before posting logs.
