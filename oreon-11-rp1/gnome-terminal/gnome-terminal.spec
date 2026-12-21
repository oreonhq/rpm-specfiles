# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash b8daf3f08545172c4d2885733f720361ab0349ea669b99245eed4ad16ed3de28
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: gnome-terminal
Version: 3.60.0
Release: 1%{?dist}
Summary: Terminal emulator for GNOME
License: GPL-3.0-or-later AND GFDL-1.3-only
URL: https://wiki.gnome.org/Apps/Terminal
Source0: https://download.gnome.org/sources/gnome-terminal/3.60/gnome-terminal-3.60.0.tar.xz

Requires: dbus
Requires: gsettings-desktop-schemas
Requires: libhandy
Requires: vte291
Requires: vte-profile

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: patchelf
BuildRequires: pkgconfig(dconf)
BuildRequires: pkgconfig(glib-2.0)
BuildRequires: pkgconfig(gsettings-desktop-schemas)
BuildRequires: pkgconfig(gtk+-3.0)
BuildRequires: pkgconfig(libhandy-1)
BuildRequires: pkgconfig(libnautilus-extension-4)
BuildRequires: pkgconfig(libpcre2-8)
BuildRequires: pkgconfig(uuid)
BuildRequires: pkgconfig(vte-2.91)
BuildRequires: docbook-style-xsl
BuildRequires: gettext-devel
BuildRequires: gcc-c++
BuildRequires: itstool
BuildRequires: libxslt
BuildRequires: systemd-rpm-macros
BuildRequires: yelp-tools
BuildRequires: desktop-file-utils
BuildRequires: appstream
%endif

%description
gnome-terminal is a terminal emulator for the GNOME desktop. It supports
multiple terminals in a single window (tabs) and profiles.

%package nautilus
Summary: GNOME Terminal extension for Nautilus
Requires: gnome-terminal%{?_isa} = %{version}-%{release}
Provides: nautilus-open-terminal = %{version}-%{release}
Obsoletes: nautilus-open-terminal < 0.20-8

%description nautilus
This package provides a Nautilus extension that adds the 'Open in Terminal'
option to the right click menu in Nautilus.

%prep
%oreon_sha256
%autosetup -n gnome-terminal-3.60.0 -p1

%build
%oreon_meson -Ddocs=true -Dnautilus_extension=true -Dsearch_provider=true
%oreon_meson_build

%install
%oreon_meson_install
find %{buildroot} -type f | while read -r f; do
  file -b "$f" | grep -q '^ELF' || continue
  r=$(patchelf --print-rpath "$f")
  if [ -n "$r" ]; then
    chmod u+w "$f"
    patchelf --remove-rpath "$f"
  fi
done
%oreon_filelist
python3 - %{_builddir}/%{name} << 'PY'
import sys
from pathlib import Path
base = sys.argv[1]
rules = [
    ('nautilus', ('libterminal-nautilus.so', 'Terminal.Nautilus.metainfo.xml')),
]
moved = {name: [] for name, _ in rules}
for suffix in ('.files', '-devel.files'):
    lst = Path(base + suffix)
    if not lst.exists():
        continue
    keep = []
    for line in lst.read_text().splitlines():
        item = line.split()[-1] if line else ''
        for name, needles in rules:
            if any(n in item for n in needles):
                moved[name].append(line)
                break
        else:
            keep.append(line)
    lst.write_text('\n'.join(keep) + ('\n' if keep else ''))
for name, lines in moved.items():
    out = Path(base + '-' + name + '.files')
    prev = out.read_text().splitlines() if name == 'devel' and out.exists() else []
    out.write_text('\n'.join(prev + lines) + ('\n' if prev + lines else ''))
PY

%files -f %{_builddir}/%{name}.files
%license COPYING
%license COPYING.GFDL
%doc README.md
%dir %{_datadir}/xdg-terminals
%dir %{_libdir}/gnome-terminal

%files nautilus -f %{_builddir}/%{name}-nautilus.files
