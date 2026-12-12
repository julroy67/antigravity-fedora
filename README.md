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

The last command downloads Antigravity (about 210 MB), builds the RPM and installs
it. Then start **Antigravity** from the application menu, or run
`antigravity-fedora`.

## Update

```bash
sudo antigravity-update
```

It does nothing if you already have the latest version. `dnf upgrade` updates only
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
sudo dnf install git curl rpm-build desktop-file-utils ImageMagick python3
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
- **Verification.** Files are downloaded over HTTPS from Google's servers. The
  script does not check a signature or a published checksum.

## How it works

1. `antigravity-update` reads the latest version from Google's download page and
   compares it with the installed package.
2. It downloads the official tarball for your architecture.
3. `rpmbuild` unpacks it, extracts the icon, and adds the launcher and menu entry.
4. `dnf` installs the result, and the temporary files are deleted.

| File | Purpose |
|---|---|
| `antigravity-update` | Checks, downloads, builds and installs |
| `antigravity-builder.spec` | The COPR package: the update command and the files it needs |
| `antigravity-fedora.spec.in` | The application package, built on your machine |
| `antigravity-fedora.sh` | Launcher, installed as `/usr/bin/antigravity-fedora` |
| `antigravity-fedora.desktop` | Application menu entry |
| `asar-extract.py` | Extracts the icon from the application |
| `.copr/Makefile` | Creates the source package on COPR |

### Releasing a new version of the tool

New Antigravity releases need no change here. After changing the packaging:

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
