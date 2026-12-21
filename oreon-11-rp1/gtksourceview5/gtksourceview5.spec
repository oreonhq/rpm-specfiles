# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash b06b636c44e6bd6381ba7f9f737953492b1ef493ab2b18985426192001bcc2b3
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: gtksourceview5
Version: 5.22.1
Release: 1%{?dist}
Summary: GtkSourceView
License: LGPL-2.1-or-later
URL: https://download.gnome.org
Source0: https://download.gnome.org/sources/gtksourceview/5.22/gtksourceview-%{version}.tar.xz

Requires: hicolor-icon-theme

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: patchelf
BuildRequires: gettext
BuildRequires: vala
BuildRequires: pkgconfig(glib-2.0) >= 2.76
BuildRequires: pkgconfig(gio-2.0) >= 2.76
BuildRequires: pkgconfig(gobject-2.0) >= 2.76
BuildRequires: pkgconfig(gtk4) >= 4.17
BuildRequires: pkgconfig(fribidi) >= 0.19.7
BuildRequires: pkgconfig(libpcre2-8) >= 10.21
BuildRequires: pkgconfig(libxml-2.0) >= 2.6
BuildRequires: pkgconfig(fontconfig)
BuildRequires: pkgconfig(gobject-introspection-1.0)
BuildRequires: libxml2
BuildRequires: pkgconfig(pangoft2)
BuildRequires: pkgconfig(sysprof-capture-4)
BuildRequires: gi-docgen
%endif

%description
GtkSourceView

%package devel
Summary: GtkSourceView
Requires: gtksourceview5%{?_isa} = %{version}-%{release}
Recommends: gtksourceview5-doc = %{version}-%{release}

%description devel
GtkSourceView

%package doc
Summary: Documentation files for gtksourceview5
BuildArch: noarch
Recommends: gtksourceview5-devel = %{version}-%{release}

%description doc
This package contains developer documentation for gtksourceview5.

%prep
%oreon_sha256
%autosetup -n gtksourceview-%{version} -p1

%build
%oreon_meson -Ddocumentation=true -Dsysprof=true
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
    ('doc', ('/share/doc/gtksourceview',)),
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

%files -f %{_builddir}/%{name}.files
%license COPYING

%files devel -f %{_builddir}/%{name}-devel.files

%files doc -f %{_builddir}/%{name}-doc.files
