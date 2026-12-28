<p align="center"><img src="assets/app-icon/gridcraft-1024.png" width="104" alt="Celgrina"></p>

# Celgrina

**Foi de calcul pentru Windows · Windows x64 spreadsheet**

[Descărcări / Downloads](https://github.com/ciprianpentelescu/celgrina/releases) · [Raportează o problemă / Report a bug](https://github.com/ciprianpentelescu/celgrina/issues)

## Ediția preliminară 0.40.0

Celgrina este o ediție independentă bazată pe [GridCraft](https://github.com/storytold/gridcraft). Păstrează diacriticele românești la exportul PDF și poate încorpora fonturile instalate când permisiunile fontului permit acest lucru. Pentru a verifica un document, copiază din PDF textul „ăâîșț ĂÂÎȘȚ” și compară-l cu originalul.

- **MSI** instalează aplicația pentru utilizatorul curent și adaugă Celgrina în meniul Start. Nu schimbă asocierile de fișiere.
- **ZIP** se dezarhivează într-un folder nou. Deschide `celgrina.exe`. Ambele variante salvează preferințele în `%APPDATA%\Celgrina`.
- **Actualizări** din meniul Ajutor deschid pagina de lansări. Descărcarea și instalarea sunt manuale.

Pachetele sunt nesemnate digital. Compară rezultatul comenzii `Get-FileHash` cu valoarea din `SHA256SUMS.txt`. Fiind o versiune preliminară, folosește copii ale documentelor importante. Nu toate fonturile permit încorporarea, iar exportul nu garantează conformitatea PDF/A.

## Windows preview 0.40.0

This independent edition is based on [GridCraft](https://github.com/storytold/gridcraft) and the [Romanian PDF export changes](https://github.com/storytold/gridcraft/pull/3354). Its version numbers and releases are independent. The preview includes a Windows desktop app and a command-line tool. Use the per-user MSI or extract the ZIP and open `celgrina.exe`. Both store preferences in the same Celgrina profile. Help → Check for Updates opens the release list on request. Packages are unsigned. Verify SHA-256 checksums and test with copies of important workbooks.

## Build from source

Use Windows x64, Python 3, Rust 1.95 GNU with MinGW-w64 and windres, Git and WiX 5. Set `CRAFT_FONTS_DIR` to a [craft-fonts](https://github.com/storytold/craft-fonts) checkout. This preview uses revision `b076417b5880bd4154bd22f00695b1d28c6bea83`. Internal crate names and file format identifiers retain upstream names for compatibility.

```powershell
$env:RUSTFLAGS = "--remap-path-prefix=$HOME=build"
$env:GRIDCRAFT_REQUIRE_WINRES = "1"
$env:CARGO_PROFILE_RELEASE_LTO = "off"
$env:CARGO_PROFILE_RELEASE_OPT_LEVEL = "1"
cargo build --locked --release -p gridcraft -p gridcraft-cli
python tools/package.py wix
```

Use only `tools/package.py` for this edition. The remaining upstream packaging references and technical documentation describe the original project. ArtCraft's trademarks and artwork are excluded. Celgrina is independent of the upstream team.

## Licenses

[MIT](LICENSE-MIT) or [Apache-2.0](LICENSE-APACHE). See [NOTICE](NOTICE) and [ATTRIBUTION.md](ATTRIBUTION.md) for original credits and third-party material. Font licenses are included with the binaries.
