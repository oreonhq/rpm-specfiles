# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash a1ee07b7b12673c32d7fc73ca158a50c1a4dc69ab35b65e94d24d38ac875345e
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: gupnp
Version: 1.6.10
Release: 1%{?dist}
Summary: A framework for creating UPnP devices and control points
License: LGPL-2.1-or-later
URL: https://gitlab.gnome.org/GNOME/gupnp
Source0: https://download.gnome.org/sources/gupnp/1.6/gupnp-%{version}.tar.xz

Requires: dbus
Requires: gssdp

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: patchelf
BuildRequires: docbook-style-xsl
BuildRequires: gi-docgen
BuildRequires: gobject-introspection-devel
BuildRequires: vala
BuildRequires: libxslt
BuildRequires: pkgconfig(gssdp-1.6)
BuildRequires: pkgconfig(libsoup-3.0)
BuildRequires: pkgconfig(libxml-2.0)
BuildRequires: pkgconfig(uuid)
BuildRequires: pkgconfig(libnm)
%endif

%description
GUPnP is an object-oriented open source framework for creating UPnP devices
and control points, written in C using GObject and libsoup.

%package devel
Summary: Development files for %{name}
Requires: %{name}%{?_isa} = %{version}-%{release}
Recommends: gupnp-docs = %{version}-%{release}

%description devel
The %{name}-devel package contains libraries and header files for
developing applications that use %{name}.

%package docs
Summary: Documentation for gupnp
BuildArch: noarch
Requires: gupnp = %{version}-%{release}

%description docs
This package contains the API documentation for gupnp.

%prep
%oreon_sha256
%autosetup -p1

%build
%oreon_meson -Dcontext_manager=network-manager -Dgtk_doc=true -Dexamples=false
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
    ('docs', ('/doc/gupnp',)),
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
%doc AUTHORS README.md

%files devel -f %{_builddir}/%{name}-devel.files

%files docs -f %{_builddir}/%{name}-docs.files
