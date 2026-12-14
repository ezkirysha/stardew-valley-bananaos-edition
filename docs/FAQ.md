# FAQ / Частые вопросы

**Does Lite contain the game?**  
No. Build it from the pinned upstream CIA and supply Content from your own licensed PC copy.

**What if the `3ds` or `sdv3ds` folders are missing?**  
If `3ds` or `sdv3ds` is missing under `sdmc`, create the missing folders manually before copying `Content`. See [English installation guide](INSTALL_EN.md) / [Русская инструкция](INSTALL_RU.md).

**Why is my name AZAHAR?**  
Edit `names.txt` as described in the installation guide, restart and select the fields during character creation.

**Why is there no sound?**  
Make sure conversion is enabled and `sdmc/3ds/dspfirm.cdc` exists with the correct filename. The tested Peel configuration accepts an empty file.

**Why is the updater disabled?**  
The upstream installer is not designed for our converted `.3ds` workflow on Peel. A new upstream release requires a compatible patch.

**Can I close the game from its own menu?**  
On the tested Peel version this may lead to a black screen. Save first and exit through Peel instead.

**Is every device supported?**  
Only the RG DS Plus / BananaOS / Peel 3DS configuration was tested.

Русская инструкция: [INSTALL_RU.md](INSTALL_RU.md).
