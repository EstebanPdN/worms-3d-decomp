<h1 align="center">Worms 3D Decomp</h1>

<p align="center">
  <a href="https://github.com/EstebanPdN/worms-3d-decomp/releases"><img src="https://img.shields.io/github/v/release/EstebanPdN/worms-3d-decomp?include_prereleases&amp;sort=date&amp;display_name=tag&amp;label=release&amp;color=207451" alt="Newest release including prereleases" height="22"></a>
  <a href="#run-on-macos"><img src="https://img.shields.io/badge/dynamic/xml?url=https%3A%2F%2Fgithub.com%2FEstebanPdN%2Fworms-3d-decomp%2Freleases.atom&amp;query=substring-before%28substring-after%28%2F%2F%2A%5Blocal-name%28%29%3D%27entry%27%5D%5B1%5D%2F%2A%5Blocal-name%28%29%3D%27content%27%5D%2C+%27Worms-3D-%27%29%2C+%27.zip%27%29&amp;label=platform&amp;color=466982" alt="Platform of the Mac preview" height="22"></a>
  <a href="https://github.com/EstebanPdN/worms-3d-decomp/releases"><img src="https://img.shields.io/github/downloads/EstebanPdN/worms-3d-decomp/total?label=downloads&amp;color=29698A" alt="Downloads of all GitHub release assets, including checksums and QR codes" height="22"></a>
  <a href="https://github.com/EstebanPdN/worms-3d-decomp/issues"><img src="https://img.shields.io/github/issues/EstebanPdN/worms-3d-decomp?label=issues&amp;color=7559A2" alt="Open issues" height="22"></a>
  <a href="https://github.com/EstebanPdN/worms-3d-decomp"><img src="https://img.shields.io/github/stars/EstebanPdN/worms-3d-decomp?style=flat&amp;color=a56c19&amp;label=stars" alt="GitHub stars" height="22"></a>
</p>

<p align="center">
  <img src="docs/assets/logo-hd.png" alt="Worms 3D" width="460">
</p>

<p align="center">
  <strong>A GameCube decompilation and native Mac preview of <em>Worms 3D</em> for Apple silicon.</strong>
</p>

<p align="center">
  <a href="#download-and-installation">Download</a> ·
  <a href="#features">Features</a> ·
  <a href="https://estebanpdn.github.io/worms-3d-decomp/">Function map</a> ·
  <a href="#building">Build guide</a> ·
  <a href="#credits">Credits</a> ·
  <a href="#community-and-bug-reports">Bug reports</a>
</p>

<p align="center">
  <a href="https://estebanpdn.github.io/"><img src="https://raw.githubusercontent.com/EstebanPdN/CitroGX/1954162cdf331aaa0b5793b4b95fcc43497b8c1d/docs/images/website.svg" alt="Website" width="142" height="46"></a>
  <a href="https://estebanpdn.github.io/discord"><img src="https://raw.githubusercontent.com/EstebanPdN/CitroGX/1954162cdf331aaa0b5793b4b95fcc43497b8c1d/docs/images/discord-official.svg" alt="Join Discord" width="166" height="46"></a>
  <a href="https://www.youtube.com/@EstebansForge"><img src="https://raw.githubusercontent.com/EstebanPdN/CitroGX/1954162cdf331aaa0b5793b4b95fcc43497b8c1d/docs/images/youtube.svg" alt="YouTube" width="142" height="46"></a>
  <a href="https://www.patreon.com/c/EstebanPdN"><img src="https://raw.githubusercontent.com/EstebanPdN/CitroGX/1954162cdf331aaa0b5793b4b95fcc43497b8c1d/docs/images/patreon.svg" alt="Support on Patreon" width="216" height="46"></a>
</p>

<p align="center">This project was developed with the help of <a href="https://openai.com/codex/">OpenAI Codex</a> and <a href="https://claude.com/product/claude-code">Claude Code</a>.</p>

## Features

Play a Quick Start match on Apple silicon or explore the [function map](https://estebanpdn.github.io/worms-3d-decomp/) to see how the European GameCube code was recovered.

I tested the title screen, menus and start of a two-team match. A complete match and the other modes are still untested.

<p align="center">
  <img src="https://raw.githubusercontent.com/EstebanPdN/estebanpdn.github.io/8a0bf8b0bfa7a591c1e2abbf6f262931583fd488/public/assets/captures/worms-3d/tower.webp" alt="Related Nintendo 3DS port showing a tower match" width="720"><br>
  <sub>The <a href="https://github.com/EstebanPdN/worms-3ds">Nintendo 3DS port</a> built from this work. The Mac preview uses Metal.</sub>
</p>

<a id="how-much-have-i-recovered"></a>

<details>
<summary>How much have I recovered?</summary>

**17,214 functions covering 3,017,696 of 3,523,296 instruction bytes (85.64980064%)** for disc ID `GWMP8P`, revision 0. My ledger counts a function once its linked instructions match the reference build. The denominator is the size of all nonempty text sections in the original DOL, including the startup section. A short function contributes fewer bytes than a long one. Data, textures, levels, music, scripts, and playability are outside this percentage.

| Source recorded in my ledger | Functions | Exact instruction bytes |
| --- | ---: | ---: |
| My project's matching units, including generated families and automatic decompilation | 16,719 | 2,928,436 |
| Lua runtime and library build variants | 383 | 67,016 |
| Public Lua, newlib and zlib sources matched directly | 112 | 22,244 |
| **All admitted units** | **17,214** | **3,017,696** |

The first row covers **83.11637739%** of the original text. It identifies where the matching implementation lives. It includes 7,722 functions in the generated-family directory and 1,811 in the automatic decompilation directory. I use those figures to track the work on my project. The records do not measure how many bytes I typed by hand. The original game and the libraries retain their own authorship.

You can check every recorded address, length and SHA-256 against your own disc. The verifier rejects overlaps and recomputes the denominator from the DOL header. This repeats the accounting and the disc comparison. The historical PowerPC compiler and per-unit ELF evidence used to admit a match are separate from the native Mac build.

```sh
python3 tools/verify_progress.py "/path/to/GWMP8P/sys/main.dol"
```

</details>

<a id="installation"></a>
<a id="releases"></a>

## Download and installation

<a id="run-on-macos"></a>

<p align="center">
  <a href="https://github.com/EstebanPdN/worms-3d-decomp/releases/download/macos-preview-01/Worms-3D-macOS-arm64.zip">Download macOS arm64 · macos-preview-01</a> ·
  <a href="https://github.com/EstebanPdN/worms-3d-decomp/releases/tag/macos-preview-01">Release notes</a> ·
  <a href="https://github.com/EstebanPdN/worms-3d-decomp/releases">All releases</a>
</p>

1. Use an Apple Silicon Mac with macOS 27 or later and a Metal-capable display environment. Install SDL3 with Apple Silicon Homebrew using `brew install sdl3`. The executable loads SDL3 from `/opt/homebrew/opt/sdl3/lib/libSDL3.0.dylib`.
2. Extract your own European GameCube disc into a folder. Using [nodtool](https://github.com/encounter/nod/releases/tag/v2.0.0-alpha.12), run `nodtool extract "Worms 3D.rvz" "GWMP8P"`. The same command accepts a clean GameCube ISO. Keep the full `files/` and `sys/` directories together. The expected SHA-256 of `sys/main.dol` is `bb1b36b9bbb806688e616208254907ae2af59d2e191ff839b3a046a6c2c6f514`.
3. Download and unzip **Worms-3D-macOS-arm64.zip**. Open **Worms 3D.app** and select the extracted folder. To pass it on launch, use the command below. The preview is ad-hoc signed. macOS may ask you to approve opening a downloaded app in **Privacy & Security**.

```sh
open -a "./Worms 3D.app" --args "$PWD/GWMP8P"
```

Press **Return** at the title. Use the **arrow keys** to navigate, **Space** for A and **left Shift** for B. Click the lower screen for touch controls. On a controller the right face button is A and the lower face button is B. Save data lives under `~/Library/Application Support/Worms3D/`.

## Graphics

The Mac port uses [Metal](port/platform/macos) for graphics and SDL3 for input. The [Nintendo 3DS port](https://github.com/EstebanPdN/worms-3ds) runs on separate hardware.

## Building

<a id="build-the-mac-app"></a>

I used Apple Clang on Apple Silicon, Python 3, zsh and Homebrew SDL3. Install the Xcode command-line tools and select an SDK that supports macOS 27. The build compiles the recovered units as native arm64 code, emits LLVM IR for the linker, then links the platform code against SDL3 and Metal. Allow several GB of temporary space.

```sh
git clone https://github.com/EstebanPdN/worms-3d-decomp.git
cd worms-3d-decomp
brew install sdl3
python3 tools/verify_progress.py "/path/to/GWMP8P/sys/main.dol"
zsh port/build.sh "/path/to/GWMP8P"
zsh port/package-macos.sh
open -a "./port/build/Worms 3D.app" --args "/path/to/GWMP8P"
```

Run `python3 port/tests/check_lift.py` to test the compiler and its error reports without disc data. If compilation stops, check `port/build/work/lift-errors.json` for object files or `port/build/work/lift-ir-errors.json` for LLVM IR.

The default output directory is `port/build/`. The app includes my port code and twelve interface graphics drawn for the port. It reads original textures, scripts, levels, audio and DOL data from your extracted folder. I left the optional *Ultimate Mayhem* asset packs out of this preview.

<a id="where-to-find-the-code"></a>

<details>
<summary>Where to find the code</summary>

- [Matching source](source/matching) and [unit definitions](config/GWMP8P/game-units) contain the C/C++ implementations, reference entry points and per-unit settings.
- [Recovery ledger](analysis/recovery-ledger.json) and [reference linker scripts](analysis) record the function identities, lengths, instruction hashes and placements. Historical `build/lua-*-source` names in the ledger refer to intermediate Lua builds. The upstream Lua distribution and the converted native sources are in [source/vendor](source/vendor) and [port/core/lua](port/core/lua).
- [Native core](port/core), [platform layer](port/platform) and [conversion and linking tools](port/tools) build the Mac version. Some unmatched routines still use mechanically translated C++ or stubs. They do not increase the exact-match total.
- [Tracker source and public data](docs) are the HTML, JavaScript, styles and function map served by GitHub Pages. My [original tracker pipeline](tracker) builds the map from private reference-build receipts. The published snapshot runs directly from GitHub. To run the site locally, use `python3 -m http.server 8000 --directory docs` and open `http://localhost:8000/`.

</details>

[Contributors](https://github.com/EstebanPdN/worms-3d-decomp/graphs/contributors) · [How I developed this project](AI_DEVELOPMENT.md)

## License

The game, artwork, audio and trademarks belong to their respective rights holders. The [vendor sources](source/vendor) retain their copyright and license notices. See [the tracker assets](docs/assets) for the SIL Open Font Licenses for Nunito and Lilita One.

## Credits

Team17 made *Worms 3D*. I recovered the matching functions, built the tracker and developed the native ports. I used Ghidra for function discovery and REA for instruction analysis.

Thanks to the Lua, zlib, newlib, STLport, GCC STL and SDL3 contributors.

<a id="bug-reports"></a>

## Community and bug reports

[Join the Discord](https://estebanpdn.github.io/discord) for help. [Open an issue](https://github.com/EstebanPdN/worms-3d-decomp/issues) with your Mac model, macOS version, SDL3 version, disc revision and the last action you took. Keep disc files and saves private.
