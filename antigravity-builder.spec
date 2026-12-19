# The package published on COPR. It contains only this repository's own files:
# Antigravity itself is downloaded from Google on the user's machine.

Name:           antigravity-builder
Version:        1.0.2
Release:        1%{?dist}
Summary:        Installs and updates Google Antigravity on Fedora

License:        MIT
URL:            https://github.com/julroy67/antigravity-fedora
# COPR accepts only one .spec file per source package, hence .spec.in below.
Source0:        antigravity-update
Source1:        antigravity-fedora.spec.in
Source2:        antigravity-fedora.sh
Source3:        antigravity-fedora.desktop
Source4:        README.md
Source5:        LICENSE

BuildArch:      noarch

Requires:       coreutils
Requires:       curl
Requires:       desktop-file-utils
Requires:       dnf
Requires:       gawk
Requires:       grep
Requires:       ImageMagick
Requires:       rpm-build
Requires:       sed
Requires:       squashfs-tools

%description
Antigravity is proprietary software from Google and is not included in this
package. Instead, this package provides the antigravity-update command, which
downloads the latest release from Google, builds an RPM from it on your machine
and installs it.

Run "sudo antigravity-update" to install Antigravity, and again to update it.

Unofficial packaging, not affiliated with or endorsed by Google.

%prep
%setup -q -c -T
cp -p %{SOURCE4} %{SOURCE5} .

%build

%install
install -Dpm 0755 %{SOURCE0} %{buildroot}%{_bindir}/antigravity-update
install -d %{buildroot}%{_datadir}/%{name}
install -pm 0644 %{SOURCE1} %{SOURCE2} %{SOURCE3} %{buildroot}%{_datadir}/%{name}/

%check
bash -n %{buildroot}%{_bindir}/antigravity-update

%files
%license LICENSE
%doc README.md
%{_bindir}/antigravity-update
%{_datadir}/%{name}/

%changelog
* Sat Dec 19 2026 Julien Humbert <198724+julroy67@users.noreply.github.com> - 1.0.2-1
- Build from Google's AppImage: the update manifest no longer lists the .deb
- Follow the renamed program (antigravity-app) and window class

* Sat Dec 12 2026 Julien Humbert <198724+julroy67@users.noreply.github.com> - 1.0.1-1
- Open antigravity:// links in the application
- Find releases through Google's update manifest and verify their checksum
- Download the smaller .deb instead of the tarball
- Rebuild the application when its packaging changes

* Sat Dec 12 2026 Julien Humbert <198724+julroy67@users.noreply.github.com> - 1.0.0-1
- First release
