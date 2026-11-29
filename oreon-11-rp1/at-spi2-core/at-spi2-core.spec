# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 7ce81820ddf873b8d930177e0790f730f60d22d8e0acee9ba8f75d8202598de3
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: at-spi2-core
Version: 2.62.2
Release: 1%{?dist}
Summary: Accessibility infrastructure
License: LGPL-2.1-or-later
URL: https://download.gnome.org
Source0: https://download.gnome.org/sources/at-spi2-core/2.62/at-spi2-core-%{version}.tar.xz

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: patchelf
BuildRequires: gettext
BuildRequires: pkgconfig(gio-2.0) >= 2.28.0
BuildRequires: pkgconfig(glib-2.0) >= 2.67.4
BuildRequires: pkgconfig(gmodule-2.0) >= 2.0.0
BuildRequires: pkgconfig(gobject-2.0) >= 2.0.0
BuildRequires: pkgconfig(gobject-introspection-1.0)
BuildRequires: pkgconfig(libsystemd)
BuildRequires: pkgconfig(libxml-2.0) >= 2.9.1
BuildRequires: /usr/bin/gi-docgen
BuildRequires: python3-devel
BuildRequires: pkgconfig(dbus-1) >= 1.5
BuildRequires: pkgconfig(x11)
BuildRequires: pkgconfig(xi)
BuildRequires: pkgconfig(xtst)
%endif

%description
Accessibility infrastructure

%package -n libatk-bridge-2.0
Summary: libatk-bridge-2.0

%description -n libatk-bridge-2.0
libatk-bridge-2.0

%package devel
Summary: Accessibility infrastructure
Requires: at-spi2-core%{?_isa} = %{version}-%{release}
Requires: libatk-bridge-2.0%{?_isa} = %{version}-%{release}

%description devel
Accessibility infrastructure

%prep
%oreon_sha256
%autosetup -p1

%build
%oreon_meson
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
python3 - %{_builddir}/%{name}.files << 'PY'
import sys
from pathlib import Path
subs = {
    "libatk-bridge-2.0": ["/libatk-bridge-2.0.so.", "/atk-bridge-2.0.so."],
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
%{python3_sitearch}/gi/overrides/__pycache__/Atspi.cpython-*.opt-1.pyc

%files devel -f %{_builddir}/%{name}-devel.files

%files -n libatk-bridge-2.0 -f %{_builddir}/libatk-bridge-2.0.files
