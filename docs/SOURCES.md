# Payload sources and signing

This repository builds an installer from final, signed payload trees. It does
not reproduce the full Apple extraction, binary patching and signing pipeline.
Original installers, signing keys and development captures are not build inputs
for this repository.

## AppleIntelTGLCompat

Source and its shared headers remain in
[WhateverXe](https://github.com/b00t0x/WhateverXe). All supported macOS versions
use one RELEASE build of AppleIntelTGLCompat 0.8.1 from WEX commit
[`5e3005d`](https://github.com/b00t0x/WhateverXe/tree/5e3005d4635503f96d5569fec99eb0a451fa3d12/AppleIntelTGLCompat).
Build that checkout with `python3 tools/build.py --release`, then sign the
resulting kext with the Mod chain before importing the complete bundle into
`payloads/Common/Library/Extensions/`. The package contains no per-OS provider
copies. OS admission uses the shared WEX kernel-version selector; physical-device
and binding guards remain in the shared source. The provider also carries the
source GraphicsPolicy.plist personality, restricted to admitted Display13 Intel
framebuffer clients; it does not override policy for other GPUs.
The provider includes the USB-C DisplayPort Alt Mode capability required by
the corresponding WEX connector support, including admission when another
output such as HDMI is connected. It also recognizes the complete Linux i915
Alder Lake-P and Raptor Lake-P/U PCI ID sets, including the single-DIMM
`4626` identity; WEX must use the same updated device table.

[Machine-readable provenance](payload-provenance.json) records this single source
revision, build configuration, source file hash and final signed executable hash.
The build strips debug maps before signing. These source references do not promise
byte-identical rebuilding with a different compiler or signing invocation.
The provider source and its shared headers belong to the same WEX revision.
Both native kernel drivers depend on Compat. Compat starts only when an active
WEX publishes the compatible runtime activation ABI; it does not import EFI-only
WEX symbols into AuxKC. The shared activation header is included in provenance.
Its compatibility floor is 0.5.0, matching the bundled framebuffer dependency.
The provider release version is independent of this ABI compatibility floor.

## Graphics and compiler payloads

`payloads/Common` contains the shared TGLCompat kext, GL bundle and compiler adapter. OS-named
directories contain complete signed graphics/framebuffer, Metal, VA and OpenCL
units. Framebuffer and accelerator PCI personalities use the supported IDs recorded
in `tools/policy.json`; build and extracted-package checks require both client
match sets to agree with that list. ID additions preserve driver code and
re-sign the complete bundles. The same compiler adapter serves Monterey through Tahoe; its unchanged Apple
backend and runtime accompany those OS payloads. Big Sur uses its native compiler plugin.
The common GL payload uses one set of exact-layout URB rules for four/six/eight-bank
VS-only and six-bank VS/GS allocations. The four-bank VS allocation ends at
160 KiB; the other measured layouts end at 360 KiB. The signed executable and predecessor hashes are recorded in
`payload-provenance.json`.

The GL, VA and OS-specific OpenCL dispatches admit the same physical IDs as
the supported device list. OpenCL uses exact vendor-checked bitmaps to fit
its existing code padding. Original compiler backends remain byte-identical;
these additions do not alter shader, URB or codec behavior. The signed file
hashes and accepted ID set are recorded under `userspace_admission` in the
provenance file and checked before package validation.

The imported assets preserve the established Data paths and OS-specific ABI
adaptations. The builder never rewrites them or chooses hardware/connector paths.

The Sequoia/Tahoe `impostor.dylib` and `TGLVA` companions select the OS family
without a product-build allowlist. Metal checks the method types and descriptor
private-pointer contract; VA retains its donor vtable and SPS input checks.
`servicing_adapters` in `payload-provenance.json` records the companion source
hashes and signed outputs. The servicing adaptation preserves `descriptor.dylib`,
`libigdmd.dylib` and the donor driver code/data. The enclosing bundles are sealed
with the Mod chain.
Package build/test checks cover the servicing adapters in both normal payloads
and AutoPkg resources. Source-build labels remain provenance only.
The companion also replaces the imported bridge's numeric shared-cache threshold
with dyld's current cache range. Only its symbol-resolved, byte-verified predicate
entry is redirected in process memory; projection code and the signed on-disk
bridge are unchanged. The companion remains mapped for that redirect's lifetime.

On Sonoma–Tahoe the adapter uses the OS GPUCompiler's native AIR-v4 serializer.
It checks the required APIs, System paths and shared LLVM image identity rather
than pinning compiler UUIDs. Missing APIs or incompatible inputs produce an
explicit error; there is no fallback to the previous bitcode converter.
Monterey and Ventura retain the direct path for input the TGL backend can parse.
Rejected modules are parsed and serialized to AIR-v4 by the OS-native 31001
APIs, then checked again by the backend before compilation. This preserves
precompiled shader input without replacing the Apple backend or importing
frameworks from another OS. The adapter source revision is recorded in
`payload-provenance.json`.

The Metal executable in each of the six OS payloads includes the POSH ownership
repair for [WhateverXe #47](https://github.com/b00t0x/WhateverXe/issues/47).
Command-buffer deallocation checks whether the POSH pointer belongs to the queue
and frees it only when the command buffer owns the allocation. The patch checks
the exact predecessor executable and allocation and teardown instructions before
changing code. The Mod signature seals the updated executable with the existing
bundle resources and the original signed companion binaries.

The Metal sampler surface generator sets the Gen12 Depth Stencil Resource
attribute from the backing texture's native allocation flags. Format views
follow their retained backing texture, so the sampled format preserves the
allocation's depth/stencil layout. Color allocations keep the native surface
state. This supports reading the stencil plane through the
[X32_Stencil8 view](https://developer.apple.com/documentation/metal/mtlpixelformat/x32_stencil8).
Stencil views use the native stencil plane's array stride, preserving its
layout when the parent depth plane has a different stride. The correction
preserves row pitch, tiling, auxiliary mode and resource lifetime. Exact input and instruction guards protect the donor adaptation.
`depth_stencil_surface` in `payload-provenance.json` records the generator source
hashes, predecessor hashes, code ranges and that stage's signed output hashes.

The dynamic MPS shader headers use standard four-lane vector constructors for
uint/ushort and float/half numeric conversions, replacing AIR asm declarations
that newer Metal frontends reject ([WhateverXe #84](https://github.com/b00t0x/WhateverXe/issues/84)).
The change preserves all 18 source headers and their lengths, replacing only
72 declaration lines without changing shader bodies or executable instructions.
The private eight-lane convolution intrinsics retain their original provider.
`mps_vector_conversions` records the generator revision, exact source ranges,
Depth/Stencil predecessor hashes and that stage's Mod-signed output hashes.

The VA bundles for Big Sur through Tahoe include the video conversion shader
repair for [WhateverXe #60](https://github.com/b00t0x/WhateverXe/issues/60).
The TGLVA companion checks the donor shader table and native loader contract,
then supplies the Tiger Lake translation of the Gen11 conversion program at
index 3. The companion preserves the advertised video capabilities.
`servicing_adapters` in `payload-provenance.json` records the shader and signed
companion hashes for these payloads.

The legacy low-latency AVC I/P path also supplies Gen12 translations for the
FrameChecksum and two WeightEstimate programs at their native loader owners.
The WeightEstimate pool request includes the aligned space for both translated
programs. Scalar division follows Intel IGC's non-IEEE `expandFdiv` INV/MUL
sequence. The native reservation owns the padded command range and the SPS
view accounts for the caller's input layout. The coupled WEX adaptation
converts the marked Gen9 VDEnc command range at Media-context finalization,
reads status relative to the executing VCS, and maps active references to the
Gen12 one-on-one MFX layout. The native base finalizer retains ownership of
command-stream completion. Its basis is
[Intel's Gen12 AVC implementation](https://github.com/intel/media-driver/blob/54492c0d175f298c8a2ef90955febeef30837792/media_driver/agnostic/gen12/codec/hal/codechal_vdenc_avc_g12.cpp)
and [IGC's math lowering](https://github.com/intel/intel-graphics-compiler/blob/37bf9fcc76bf54abbad694d89b6660988d12096c/visa/VisaToG4/TranslateMath.cpp).
`servicing_adapters.avc_vdenc` records the paired WEX and generator revisions,
program identities, pool request and loader contract. VA regeneration retains
the mandatory `@loader_path/P` dependency and the existing transfer companion.

The VA context factory rejects its incomplete VPHAL post-processing context
before allocation. The donor has no concrete G12 VEBOX/SFC renderer for this
path, so VideoToolbox can use its image-conversion fallback. The original
factory refusal follows
[retropineaple/WhateverXe a5f4265](https://github.com/retropineaple/WhateverXe/commit/a5f4265).
The Big Sur through Tahoe payloads distinguish standalone image processing from
codec scaler contexts: both use feature `0x800`, but their native producer hint at config
offset `0x14` is zero for standalone processing and nonzero for codecs. They
preserve the codec scaler's native creation and dimension checks. The VA
companion uses the direct client's AppleGVACore API to admit standalone
`420v` to BGRA, explicit `420v`/`NV12` to packed `2vuy`, and `x420` to RGB10
transfers within the same dimension limits.
It completes explicit colour graphs through a plane-aware Metal pass for all
client-supplied matrices, including standard matrices, colour tables and transfer
curves. This avoids texture element-size mismatches when VideoToolbox wraps
detached video surfaces. The pass reads 420v and x420 directly from their native
luma and chroma textures. Colour-free scaling retains its VideoToolbox path.
AppleGVA retains its original
VA rejection and VideoToolbox retains converter selection. The donor continues to
reject incomplete features `0x20` and `0x40`.
The standalone pass preserves explicit chroma locations and calculates its
bilinear plane and trilinear colour-table interpolation weights explicitly.
Packed YUV graphs apply the output matrix and offsets after the RGB colour stages,
without an extra RGB clamp between plain input and output matrices. They write
Cb,Y0,Cr,Y1 through views matching the IOSurface's two-byte elements or four-byte
macropixels. Chroma positions are read only when their native stage flags make
them valid; unspecified fields retain the default sampling phase. Bare packed-YUV
scaling remains outside this executor.
Core format-list entries outside the pixel executor retain an owned context
that returns a failed completion without initializing a native GPU renderer.
Its completion result is carried through the native Core synchronous and
asynchronous callers. The detached compositor checks the conversion result
before accessing or compositing the RGB texture. Runtime adaptation uses
symbols and instruction contracts, without a product-build or UUID allowlist.
Thread quiescence checks only the instruction ranges being patched. An absent
Core entry is not treated as an address-zero range when installing the consumer
guard, so a dormant thread at RIP 0 does not incorrectly reject Core creation.
Threads inside an actual patch range and Mach API failures still prevent patching.
The signed VA executable hashes are recorded in `userspace_admission.files`.
The transfer companion and its loader are recorded in `servicing_adapters`.

The original Apple-signed `libigc-tgl.dylib` must remain byte-for-byte unchanged:
the adapter checks its complete file hash. The verifier enforces that identity.
No distribution of original installation media is needed to assemble this pkg.

## Mod signing and AMFIPass

Modified payloads use the Mod certificate chain. Its leaf SHA-1 fingerprint is
`6DE7FC5377DEAC4F5FE21194684F57F553C3592C`. This fingerprint identifies the
signer; it is not a private key. CI verifies signatures and builds the pkg
without importing a signing identity or installing a private trust anchor.

The separate `extras/AMFIPass-v1.4.1-Mod-RELEASE.zip` is copied unchanged from
[the existing Mod distribution](https://github.com/b00t0x/OpenCore-Legacy-Patcher/blob/b78fdeb8ffaa78168db076dc4bcbb3c3f67c07c4/payloads/Kexts/Acidanthera/AMFIPass-v1.4.1-Mod-RELEASE.zip).
Its SHA-256 is
`71f41de42e355d2a83e6f093ef34a5b24d0a9c9a9085830b2317f1b874f56250`.
The ZIP is maintained in the repository independently of graphics pkg releases
and is configured in EFI separately. Download it from
[`extras/`](../extras/AMFIPass-v1.4.1-Mod-RELEASE.zip); it is not attached to every release.
OCLP itself is only needed when using other OCLP root patches. That combination
requires the custom OCLP build with the same Mod signing chain, as described
in the README.

CI pins [apple-codesign 0.29.0](https://github.com/indygreg/apple-platform-rs/releases/tag/apple-codesign%2F0.29.0)
for CMS/signature checks, alongside Apple's `codesign`. The Mod chain need not
be trusted by the build host. Signing happens before an asset is imported here;
there are no signing secrets in Actions.

## Installer-time package chainloading

The optional AutoPkg build uses the additional-package entry point described in
[OCLP PR #986](https://github.com/dortania/OpenCore-Legacy-Patcher/pull/986).
Upstream [AutoPkgInstaller 1.0.4](https://github.com/dortania/OpenCore-Legacy-Patcher/blob/main/payloads/Kexts/Acidanthera/AutoPkgInstaller-v1.0.4-RELEASE.zip)
registers the fixed `Library/Packages/AutoPkg-Assets.pkg` path during Installer
boot. The ZIP checked on 2026-10-27 has SHA-256
`91368c6e37002d19f5b8f39a6746790b8f73fc17a80fb27ab78d9ae743725745`.
The kext is obtained separately; this repository does not redistribute it.
Its plugin accepts Darwin 20–24 by default and provides `-autopkgbeta`.

The Graphics AutoPkg contains the existing signed payloads and native shell
scripts. It does not embed OCLP, its patch-selection engine or support DMGs.
A single script-only component selects Common and the running OS from private
script resources, then builds AuxKC. It uses the native package restart requirement,
including `postinstall-action="restart"` on that component. This component
metadata is also used by [Yubico's package builder](https://github.com/Yubico/ifd-yubico/blob/master/build-installer.sh).
The package scripts do not force a reboot or query in-progress receipts.
As documented by [munki-pkg](https://github.com/munki/munki-pkg#payload-free-packages),
`pkgbuild --nopayload` leaves no package receipt. AutoPkg success is recorded in
the install log and install history; its component identifier is not a receipt.
No OCLP application source is copied into this package.

## Repository utilities and package releases

The committed [`uninstall.sh`](../uninstall.sh) runs on its own and is maintained
across pkg versions. It removes the graphics components distributed by this
project under `/Library`, removes the scaling override, rebuilds AuxKC and
forgets the graphics receipts. It does not restore System-volume patches; use
the original patcher's restoration procedure for those.

Release assets are the standard pkg, `AutoPkg-Assets.pkg` and their checksums. AMFIPass and the uninstaller
have independent update schedules. The build does not generate an uninstaller
or copy either utility into its output.

The Metal `CS` companion preserves counter-set metadata across autorelease-pool
drains. It checks the fixed TGL initializer, class/image identity and method
contract before retaining the original name and counter array for the existing
base deallocator. Native counter identities, sample-buffer creation and sampling
remain in the donor. The loader attachment reclaims install-name padding and
appends its dependency without changing sections or previous dependency ordinals.
`counter_set_lifetime` records the source revision, predecessor chain and signed
outputs; `tools/verify.py` checks every companion and the resulting Metal files.

The stencil, MPS and counter hashes describe successive historical stages, not
three copies of the current executable. `tools/fixtures/metal_patch_history.json`
preserves their signed Git blob identities independently of the current payload.
The verifier checks every recorded stage against this corpus and checks current
Metal files against the counter output.
`python3 tools/test_metal_provenance.py --git-history` also hashes the actual
historical Git objects; it requires those
objects in the local clone. The default package tests need no Git history and
reject a self-consistent chain overwritten with the final file hashes.
