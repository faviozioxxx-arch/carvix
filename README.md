# Carvix 1.21.11 — GitHub build workspace

This workspace is based on the uploaded `systemdlc-1.21.4-patched (1).jar`.

## Important compatibility notice

The supplied file contains compiled `.class` files, not Java source. This project
therefore performs a **metadata/resource repack**, not a true source-level port:
- Fabric metadata is set to Minecraft `1.21.11`.
- The four-point sparkle logo (`assets/systemdlc/icons/logo.json`) is replaced
  with a simple Carvix `C` mark.
- Existing five-point star icons used for favourites are retained.
- Existing compiled classes, mixins, shaders, and other features are preserved.

**The original bytecode was compiled for Minecraft 1.21.4.** Changing Fabric
metadata does not update Minecraft API calls or mixin targets. The output may
fail to launch on 1.21.11. Do not treat this as a verified 1.21.11 port or
distribute it as stable. A real port requires decompiled/reconstructed source
and testing/fixing each incompatible mixin/API call against 1.21.11.

## Build locally

Requires Python 3.10+.

```bash
python scripts/build.py
```

Output:
`build/libs/carvix-1.21.11-experimental.jar`

## Build on GitHub

1. Create an empty GitHub repository named `Carvix`.
2. Upload the contents of this folder (including `.github` and `input`).
3. Open **Actions** and run **Build Carvix experimental JAR**, or push a commit.
4. Download the `carvix-experimental-jar` artifact from the workflow run.

No Gradle installation is needed for this packaging step.

## Original file

`input/carvix-original-1.21.4.jar` is kept unchanged. The build script writes a
separate output and never edits the input.
