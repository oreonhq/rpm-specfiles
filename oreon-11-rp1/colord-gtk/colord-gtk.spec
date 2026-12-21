# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash c176b889b75630a17f4e3d7ef24c09a3e12368e633496087459c8b53ac3a122d
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: colord-gtk
Version: 0.3.1
Release: 1%{?dist}
Summary: GTK support library for colord
License: LGPL-2.1-or-later
URL: https://www.freedesktop.org/software/colord/
Source0: https://www.freedesktop.org/software/colord/releases/colord-gtk-%{version}.tar.xz

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: patchelf
BuildRequires: gettext
BuildRequires: libxslt
BuildRequires: docbook5-style-xsl
BuildRequires: vala
BuildRequires: pkgconfig(colord) >= 0.1.27
BuildRequires: pkgconfig(lcms2)
BuildRequires: pkgconfig(glib-2.0)
BuildRequires: pkgconfig(gio-2.0)
BuildRequires: pkgconfig(gtk+-3.0)
BuildRequires: pkgconfig(gtk4) >= 4.4
BuildRequires: pkgconfig(gobject-introspection-1.0)
BuildRequires: gtk-doc
%endif

%description
colord-gtk is a support library for colord that provides GTK 3 and GTK 4 helpers for color management, such as sampling a display color.

%package -n libcolord-gtk2
Summary: libcolord-gtk2

%description -n libcolord-gtk2
libcolord-gtk2

%package -n libcolord-gtk4
Summary: libcolord-gtk4

%description -n libcolord-gtk4
libcolord-gtk4

%package devel
Summary: Development files for colord-gtk
Requires: colord-gtk%{?_isa} = %{version}-%{release}
Requires: libcolord-gtk2%{?_isa} = %{version}-%{release}
Requires: libcolord-gtk4%{?_isa} = %{version}-%{release}
Recommends: colord-gtk-doc = %{version}-%{release}

%description devel
The colord-gtk-devel package contains libraries and header files for
developing applications that use colord-gtk.

%package doc
Summary: Documentation files for colord-gtk
BuildArch: noarch
Recommends: colord-gtk-devel = %{version}-%{release}

%description doc
This package contains developer documentation for colord-gtk.

%prep
%oreon_sha256
%autosetup -p1

%build
%oreon_meson -Dgtk2=false -Dgtk3=true -Dgtk4=true -Dman=true -Dtests=false -Dvapi=true -Ddocs=true
%oreon_meson_build

%install
%oreon_meson_install
rm -f %{buildroot}%{_libdir}/*.la
find %{buildroot} -type f | while read -r f; do
  file -b "$f" | grep -q '^ELF' || continue
  r=$(patchelf --print-rpath "$f")
  if [ -n "$r" ]; then
    chmod u+w "$f"
    patchelf --remove-rpath "$f"
  fi
done
%oreon_filelist_devel
python3 - %{_builddir}/%{name} << 'PY'
import sys
from pathlib import Path
base = sys.argv[1]
rules = [
    ('doc', ('/share/gtk-doc/',)),
]
moved = {name: [] for name, _ in rules}
for suffix in ('.files', '-devel.files'):
    lst = Path(base + suffix)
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
python3 - %{_builddir}/%{name}.files << 'PY'
import sys
from pathlib import Path
subs = {
    "libcolord-gtk2": ["/libcolord-gtk2.so.", "/colord-gtk2.so."],
    "libcolord-gtk4": ["/libcolord-gtk4.so.", "/colord-gtk4.so."],
}
main = Path(sys.argv[1])
rows = main.read_text().splitlines()
keep = []
moved = {key: [] for key in subs}
for line in rows:
    item = line.split()[-1] if line else ''
    hit = ''
    for key, globs in subs.items():
        if any(glob in item for glob in globs):
            hit = key
            break
    if hit:
        moved[hit].append(line)
    else:
        keep.append(line)
main.write_text('\n'.join(keep) + ('\n' if keep else ''))
for key, lines in moved.items():
    Path(str(main.parent / (key + '.files'))).write_text('\n'.join(lines) + ('\n' if lines else ''))
PY

%files -f %{_builddir}/%{name}.files
%license COPYING

%files devel -f %{_builddir}/%{name}-devel.files

%files -n libcolord-gtk2 -f %{_builddir}/libcolord-gtk2.files

%files -n libcolord-gtk4 -f %{_builddir}/libcolord-gtk4.files

%files doc -f %{_builddir}/%{name}-doc.files
