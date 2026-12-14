# Lite v1.0 Builder

Python 3.9+, standard library only. Obtain `sdv3ds.cia` version 0.1.226 from the original SV3DS repository. On Windows drag the CIA onto `build.bat`, or run `python build_lite.py "sdv3ds.cia"`. The generated file is `Stardew_Valley_BananaOS_v1.0_Lite.3ds`. Source CIA is unchanged. The builder checks exact input and output SHA-256 values.

Install the output and supply the PC game's Content as described in the installation guides in the release ZIP or the repository's docs. This package contains no complete upstream CIA, generated ROM or commercial game assets.

`lite.c` and `lite.ld` document the service-file hook; the builder uses the precomputed patch records in `patch.json`, not a C compilation step.
