# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 77e26080fd644df3e339fef561bb77f901e43557dc73e620afb6c10789b9a9e8
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: accountsservice
Version: 26.27.3
Release: 1%{?dist}
Summary: D-Bus interfaces for querying and manipulating user account information
License: GPL-3.0-or-later
URL: https://www.freedesktop.org/wiki/Software/AccountsService/
Source0: https://gitlab.freedesktop.org/accountsservice/accountsservice/-/archive/%{version}/accountsservice-%{version}.tar.bz2

Requires: polkit
Requires: shadow-utils

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: patchelf
BuildRequires: gettext
BuildRequires: libxslt
BuildRequires: xmlto
BuildRequires: vala
BuildRequires: pkgconfig(gio-2.0)
BuildRequires: pkgconfig(gio-unix-2.0)
BuildRequires: pkgconfig(glib-2.0)
BuildRequires: pkgconfig(polkit-gobject-1)
BuildRequires: pkgconfig(libxcrypt)
BuildRequires: pkgconfig(dbus-1)
BuildRequires: pkgconfig(json-c) >= 0.15
BuildRequires: pkgconfig(systemd)
BuildRequires: pkgconfig(libsystemd)
BuildRequires: pkgconfig(gobject-introspection-1.0)
BuildRequires: gtk-doc
%endif

%description
D-Bus interfaces for querying and manipulating user account information

%package devel
Summary: D-Bus interfaces for querying and manipulating user account information
Requires: accountsservice%{?_isa} = %{version}-%{release}
Recommends: accountsservice-doc = %{version}-%{release}

%description devel
D-Bus interfaces for querying and manipulating user account information

%package doc
Summary: Documentation files for accountsservice
BuildArch: noarch
Recommends: accountsservice-devel = %{version}-%{release}

%description doc
This package contains developer documentation for accountsservice.

%prep
%oreon_sha256
%autosetup -p1

%build
%oreon_meson -Dadmin_group=wheel -Dgtk_doc=true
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

%files -f %{_builddir}/%{name}.files
%license COPYING

%files devel -f %{_builddir}/%{name}-devel.files

%files doc -f %{_builddir}/%{name}-doc.files
