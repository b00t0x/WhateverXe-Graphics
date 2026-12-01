# Changelog

## 0.4.6

Use with WhateverXe 0.8.7.

### Fixed

- Correct stencil sampling through texture views, including heap-backed, mipmapped and array textures.
- Fix shader compilation failures in MPS pooling and precompiled shader input rejected by the imported compiler backend.
- Fix Metal counter initialization crashes caused by released counter-set metadata.
- Prevent intermittent video-conversion initialization failures.
- Fix crashes and black output during full-screen video conversion.
- Fix native low-latency hardware H.264 encoding on the tested Tiger Lake system on Monterey through Tahoe.

Low-latency H.264 session creation on the tested Alder Lake-H system still fails on Big Sur through Tahoe. Big Sur frame drops and GPU hangs during some video workloads remain unresolved.

## 0.4.5

Update [WhateverXe](https://github.com/b00t0x/WhateverXe/releases) and WhateverXe Graphics together.

### Fixed

- Fix a failure that could interrupt video display when macOS needed to convert an 8-bit or 10-bit video frame to RGB on Big Sur through Tahoe.
- Correct color inaccuracies when scaling and converting video frames, and prevent failed conversions from being displayed as valid frames.

## 0.4.4

Update [WhateverXe](https://github.com/b00t0x/WhateverXe/releases) and WhateverXe Graphics together.

### Fixed

- Fix a regression introduced in 0.4.3 that prevented hardware H.264 encoding on Big Sur through Tahoe.

### Fix from 0.4.3

- Prevent crashes during VideoToolbox image conversion on Big Sur through Tahoe by using CPU processing ([WhateverXe #96](https://github.com/b00t0x/WhateverXe/issues/96)).

### Fixes from 0.4.2

- Preserve firmware display output when WhateverXe is missing or disabled.
- Fix a memory leak in Metal applications ([WhateverXe #47](https://github.com/b00t0x/WhateverXe/issues/47)).
- Fix a video color-conversion issue that could freeze the GPU on Big Sur through Tahoe ([WhateverXe #60](https://github.com/b00t0x/WhateverXe/issues/60)).

## 0.4.1

Use the latest [WhateverXe](https://github.com/b00t0x/WhateverXe/releases) release with this update.

### Fixed

- Update the common graphics compatibility component to recognize compatible macOS kernel updates without requiring an exact build string.

## 0.4.0

Use the latest [WhateverXe](https://github.com/b00t0x/WhateverXe/releases) release with this update.

### Added

- Add experimental automatic Graphics installation before Setup Assistant through upstream AutoPkgInstaller.

### Fixed

- Fix graphics initialization on systems using the new USB-C DisplayPort Alt Mode support.
- Extend driver matching and OpenGL, video and OpenCL acceleration to the additional GPU IDs accepted by WEX.
- Fix Metal and video compatibility with Sequoia and Tahoe updates without requiring an exact OS build match, and ensure the Metal driver can load its bundled dependencies on first use.

## 0.3.2

- Fix OpenGL texture updates and missing geometry for the measured six-bank VS-only and VS/GS URB layouts on Big Sur–Tahoe. Handle all four measured layouts in one rule set while preserving the four/eight-bank corrections.
- Update AppleIntelTGLCompat to 0.6.1 for the experimental panel path in WEX 0.6.1, retaining the 0.5.0 compatibility floor. No GPU IDs are added.
- Reject incompatible payload dependencies before packaging.

## 0.3.1

### Packaging correction

- Correct the AppleIntelTGLCompat dependency metadata that prevented installation of 0.3.0.

### Changes carried over from 0.3.0

- Add graphics payloads for Alder Lake-H/P/U and Raptor Lake-H/P/U, with the updated Compat provider for fixed HDMI/DisplayPort support. Use the latest [WhateverXe](https://github.com/b00t0x/WhateverXe/releases).
- Fix shader compilation failures on Sonoma–Tahoe using the OS-native AIR converter, based on work in [JulioNectar/Hackintosh-XPS13Plus-IrisXe-Tahoe](https://github.com/JulioNectar/Hackintosh-XPS13Plus-IrisXe-Tahoe/tree/0ad1bc5d3b9e73c918be174f791f4d739cde51e9/macos/src).
- Accept compatible compiler updates on Sonoma–Tahoe without requiring an exact UUID match; retain API and image checks and remove the previous converter fallback.

See [WEX compatibility and known issues](https://github.com/b00t0x/WhateverXe#compatibility) for remaining limitations.

## 0.3.0

Use the latest [WhateverXe](https://github.com/b00t0x/WhateverXe/releases) release for the new mobile GPU and fixed TC display support.

### Added

- Add signed graphics payloads for the Alder Lake-H/P/U and Raptor Lake-H/P/U devices accepted by WEX 0.6.0.
- Update the common AppleIntelTGLCompat provider for fixed TC HDMI/DisplayPort and scoped graphics-policy registration.

### Fixed

- Fix shader compilation failures on Sonoma–Tahoe by using the OS-native AIR converter for inputs rejected by the previous converter. This approach was informed by the compiler adapter and LLVM bridge in [JulioNectar/Hackintosh-XPS13Plus-IrisXe-Tahoe](https://github.com/JulioNectar/Hackintosh-XPS13Plus-IrisXe-Tahoe/tree/0ad1bc5d3b9e73c918be174f791f4d739cde51e9/macos/src).
- On Sonoma–Tahoe, accept compatible compiler updates without requiring an exact UUID match. Required API and image checks remain; incompatible inputs fail explicitly instead of falling back to the previous converter.

Sequoia App Store video hangs remain unresolved. See [WEX compatibility and known issues](https://github.com/b00t0x/WhateverXe#compatibility) for hardware coverage and limitations.

## 0.2.0

Works with WEX **0.3.0 or newer** on previously supported GPUs. The newly added GPUs require WEX **0.5.0**; updating both components is recommended.

### Added

- Add graphics drivers for Alder Lake-S support and the additional GPU models accepted by WEX 0.5.0.

### Fixed

- Fix observed Chrome drawing failures and incorrect rendering with antialiasing enabled.
- Correct rendering errors on smaller integrated GPUs.

See the [WEX compatibility and known issues](https://github.com/b00t0x/WhateverXe#compatibility) for tested hardware and remaining limitations.

## 0.1.0

Initial signed graphics package for WhateverXe 0.3.0 or newer, covering Big Sur through Tahoe.
