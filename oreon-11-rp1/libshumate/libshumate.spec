# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 5316878f7d6a2124d8d53bdd3a34b3656f1c2337b2082aa59ed667969c0bd8f4
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: libshumate
Version: 1.7.1
Release: 1%{?dist}
Summary: GTK toolkit providing widgets for maps
License: LGPL-2.1-or-later AND LGPL-2.0-or-later
URL: https://gitlab.gnome.org/GNOME/libshumate
Source0: https://download.gnome.org/sources/libshumate/1.7/libshumate-%{version}.tar.xz

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: patchelf
BuildRequires: gettext
BuildRequires: gperf
BuildRequires: gi-docgen
BuildRequires: vala
BuildRequires: pkgconfig(cairo)
BuildRequires: pkgconfig(gio-2.0)
BuildRequires: pkgconfig(glib-2.0)
BuildRequires: pkgconfig(gobject-2.0)
BuildRequires: pkgconfig(gobject-introspection-1.0)
BuildRequires: pkgconfig(gtk4)
BuildRequires: pkgconfig(json-glib-1.0)
BuildRequires: pkgconfig(libprotobuf-c)
BuildRequires: pkgconfig(libsoup-3.0)
BuildRequires: pkgconfig(sqlite3)
BuildRequires: pkgconfig(sysprof-capture-4)
BuildRequires: pkgconfig(harfbuzz)
BuildRequires: pkgconfig(pangocairo)
%endif

%description
libshumate is a GTK toolkit providing widgets for embedded maps.

%package devel
Summary: Development files for %{name}
Requires: %{name}%{?_isa} = %{version}-%{release}
Recommends: libshumate-doc = %{version}-%{release}

%description devel
The %{name}-devel package contains libraries and header files for
developing applications that use %{name}.

%package doc
Summary: Documentation for libshumate
BuildArch: noarch
Requires: libshumate = %{version}-%{release}

%description doc
This package contains the API documentation for libshumate.

%prep
%oreon_sha256
%autosetup -p1

%build
%oreon_meson -Dgtk_doc=true -Dvector_renderer=true -Ddemos=false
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
%oreon_filelist_devel
python3 - %{_builddir}/%{name} << 'PY'
import sys
from pathlib import Path
base = sys.argv[1]
rules = [
    ('doc', ('/doc/libshumate',)),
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
%doc AUTHORS NEWS README.md

%files devel -f %{_builddir}/%{name}-devel.files

%files doc -f %{_builddir}/%{name}-doc.files
