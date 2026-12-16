# homebrew-tap

Homebrew tap for Andlang and personal-agent releases.

## Andlang

After publishing an `acoliver/andlang-build` release, run **Actions → Prepare
Andlang formula** on main with the exact version tag or dated nightly tag.
The tap reads public downloads and checks both archives against SHA256SUMS.
Only the tap's built-in workflow token writes the update branch. Follow the
run summary link to open a PR. Review the hashes against the verified build.

Install with `brew install acoliver/tap/andlang`
on Apple Silicon macOS or x86-64 Linux with a native C toolchain. Verify
with `brew test acoliver/tap/andlang`.
