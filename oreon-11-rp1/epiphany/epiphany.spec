# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 8b8f4603f051c0cbebba3f394e5410d2c9011f80c9cda156da40d8029e030964
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: epiphany
Version: 51.3
Release: 1%{?dist}
Summary: Web browser for the GNOME desktop
License: GPL-3.0-or-later AND CC-BY-SA-3.0 AND CC0-1.0
URL: https://apps.gnome.org/Epiphany/
Source0: https://download.gnome.org/sources/epiphany/51/epiphany-%{version}.tar.xz

Requires: epiphany-runtime%{?_isa} = %{version}-%{release}

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: patchelf
BuildRequires: python3-docutils
BuildRequires: blueprint-compiler
BuildRequires: desktop-file-utils
BuildRequires: gettext-devel
BuildRequires: itstool
BuildRequires: appstream
BuildRequires: libappstream-glib-devel
BuildRequires: pkgconfig(cairo)
BuildRequires: pkgconfig(gcr-4)
BuildRequires: pkgconfig(gdk-pixbuf-2.0)
BuildRequires: pkgconfig(gio-unix-2.0)
BuildRequires: pkgconfig(glib-2.0)
BuildRequires: pkgconfig(gsettings-desktop-schemas)
BuildRequires: pkgconfig(gstreamer-1.0)
BuildRequires: pkgconfig(gtk4)
BuildRequires: pkgconfig(gtk4-unix-print)
BuildRequires: pkgconfig(hogweed)
BuildRequires: pkgconfig(iso-codes)
BuildRequires: pkgconfig(json-glib-1.0)
BuildRequires: pkgconfig(libadwaita-1)
BuildRequires: pkgconfig(libarchive)
BuildRequires: pkgconfig(libportal-gtk4)
BuildRequires: pkgconfig(libsecret-1)
BuildRequires: pkgconfig(libsoup-3.0)
BuildRequires: pkgconfig(libxml-2.0)
BuildRequires: pkgconfig(nettle)
BuildRequires: pkgconfig(pwquality)
BuildRequires: pkgconfig(sqlite3)
BuildRequires: pkgconfig(webkitgtk-6.0)
BuildRequires: pkgconfig(webkitgtk-web-process-extension-6.0)
%endif

%description
Epiphany (also known as GNOME Web) is a simple, clean, beautiful view of the
web. It is designed to be a lightweight, web browser that integrates with the
GNOME desktop.

%package runtime
Summary: Epiphany runtime
Requires: gsettings-desktop-schemas
Requires: gtk4
Requires: iso-codes
Requires: libadwaita
Requires: webkitgtk6.0
Provides: bundled(gvdb)
Provides: bundled(highlightjs)
Provides: bundled(readabilityjs)

%description runtime
This package contains the Epiphany runtime: the browser binary, web application
provider and data files.

%prep
%oreon_sha256
%autosetup -p1

%build
%oreon_meson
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
    ('main', ('org.gnome.Epiphany.desktop', 'Epiphany.SearchProvider', 'org.gnome.Epiphany.metainfo.xml', 'epiphany-search-provider')),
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

%files -f %{_builddir}/%{name}-main.files

%files runtime -f %{_builddir}/%{name}.files
%license COPYING
%doc NEWS README.md
