# Antigravity for Fedora

Install [Antigravity](https://antigravity.google), Google's agentic desktop
application, on Fedora as a native RPM, and keep it up to date with one command.

> [!NOTE]
> Unofficial packaging, not affiliated with or endorsed by Google. Antigravity is
> proprietary software, subject to Google's own terms. Neither this repository nor
> the COPR package contains the application: it is downloaded from Google and
> packaged on your own machine.

## Install

```bash
sudo dnf copr enable julroy67/antigravity-fedora
sudo dnf install antigravity-builder
sudo antigravity-update
```

The last command downloads Antigravity (about 245 MB), builds the RPM and installs
it. Then start **Antigravity** from the application menu, or run
`antigravity-fedora`.

## Update

```bash
sudo antigravity-update
```

It does nothing if you already have the latest version and packaging. `dnf upgrade` updates only
the `antigravity-builder` tool, not Antigravity itself.

| Command | What it does |
|---|---|
| `sudo antigravity-update` | Installs Antigravity, or updates it if there is a newer version |
| `antigravity-update --check` | Only compares versions; exits with 2 if an update is available |
| `sudo antigravity-update --force` | Rebuilds and reinstalls the latest version |

## Uninstall

```bash
sudo dnf remove antigravity-fedora antigravity-builder
sudo dnf copr remove julroy67/antigravity-fedora
```

## Without COPR

The same command works from a clone of this repository:

```bash
sudo dnf install git curl rpm-build desktop-file-utils ImageMagick squashfs-tools
git clone https://github.com/julroy67/antigravity-fedora.git
cd antigravity-fedora
sudo ./antigravity-update
```

## Good to know

- **Compatibility.** Tested on Fedora 44 and 45, x86_64. The script also
  supports aarch64, but that has not been tested on real hardware.
- **Two packages.** `antigravity-builder` is the tool from COPR.
  `antigravity-fedora` is the application, built on your machine and installed in
  `/opt/antigravity-fedora`. The name avoids a clash with `antigravity`, Google's
  RPM for the separate Antigravity IDE.
- **Electron flags.** List extra flags one per line in
  `~/.config/antigravity-fedora-flags.conf`, for example `--ozone-platform=wayland`.
- **Sandbox.** `chrome-sandbox` is installed setuid root. Electron uses it when
  unprivileged user namespaces are disabled.
- **Verification.** Files are downloaded over HTTPS from Google's servers and checked
  against the SHA-512 checksum in Google's update manifest. Google does not publish a
  signature for them, as far as we know.

## How it works

1. `antigravity-update` reads the latest version from the manifest that Antigravity's
   own updater uses, and compares it with the installed package.
2. It downloads Google's AppImage for your architecture and verifies its checksum.
3. `rpmbuild` unpacks it, without running it, and adds the launcher, menu entry and icons.
4. `dnf` installs the result, and the temporary files are deleted.

| File | Purpose |
|---|---|
| `antigravity-update` | Checks, downloads, builds and installs |
| `antigravity-builder.spec` | The COPR package: the update command and the files it needs |
| `antigravity-fedora.spec.in` | The application package, built on your machine |
| `antigravity-fedora.sh` | Launcher, installed as `/usr/bin/antigravity-fedora` |
| `antigravity-fedora.desktop` | Application menu entry |
| `.copr/Makefile` | Creates the source package on COPR |

### Releasing a new version of the tool

New Antigravity releases need no change here. If you change how the application is
packaged, increase `Release` in `antigravity-fedora.spec.in` (and never reset it), so
that existing users get the change. Then, for any change:

```bash
rpmdev-bumpspec -n X.Y.Z -c "Describe the change" antigravity-builder.spec
git commit -am "Release X.Y.Z"
git push
```

## Issues

Report packaging problems in the
[issue tracker](https://github.com/julroy67/antigravity-fedora/issues). Problems
with the application itself should go to Google.

## License

The packaging files are available under the [MIT License](LICENSE). Antigravity
itself is covered by Google's terms.
