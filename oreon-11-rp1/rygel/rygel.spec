# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 6e2bd8d4e8bd047f9eeb6909171de3e6c2161f0d6e2975a575d09fd14665de86
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: rygel
Version: 46.1
Release: 1%{?dist}
Summary: A collection of UPnP/DLNA services
License: LGPL-2.1-or-later AND CC-BY-SA-3.0
URL: https://wiki.gnome.org/Projects/Rygel
Source0: https://download.gnome.org/sources/rygel/46/rygel-%{version}.tar.xz

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: patchelf
BuildRequires: desktop-file-utils
BuildRequires: docbook-style-xsl
BuildRequires: gettext
BuildRequires: gobject-introspection-devel
BuildRequires: gtk-doc
BuildRequires: libunistring-devel
BuildRequires: systemd-rpm-macros
BuildRequires: vala
BuildRequires: valadoc
BuildRequires: python3-docutils
BuildRequires: pkgconfig(gee-0.8)
BuildRequires: pkgconfig(gst-editing-services-1.0)
BuildRequires: pkgconfig(gstreamer-1.0)
BuildRequires: pkgconfig(gstreamer-pbutils-1.0)
BuildRequires: pkgconfig(gtk4)
BuildRequires: pkgconfig(gupnp-1.6)
BuildRequires: pkgconfig(gupnp-av-1.0)
BuildRequires: pkgconfig(gupnp-dlna-2.0)
BuildRequires: pkgconfig(libmediaart-2.0)
BuildRequires: pkgconfig(libsoup-3.0)
BuildRequires: pkgconfig(sqlite3)
BuildRequires: pkgconfig(systemd)
BuildRequires: pkgconfig(tinysparql-3.0)
%endif

%description
Rygel is a home media solution (UPnP AV MediaServer) that allows you to easily
share audio, video and pictures to other devices. Additionally, it also
provides a collection of utilities and plugins.

%package devel
Summary: Development files for %{name}
Requires: %{name}%{?_isa} = %{version}-%{release}

%description devel
The %{name}-devel package contains libraries and header files for
developing applications that use %{name}.

%package localsearch
Summary: Rygel plugin for LocalSearch
Requires: rygel%{?_isa} = %{version}-%{release}

%description localsearch
This package contains the Rygel plugin that exposes media indexed by LocalSearch.

%prep
%oreon_sha256
%autosetup -p1

%build
%oreon_meson -Dapi-docs=true -Dintrospection=enabled -Dexamples=false -Dtests=false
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
    ('localsearch', ('librygel-localsearch.so', 'localsearch.plugin')),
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
%license COPYING.logo
%doc AUTHORS NEWS README.md
%config(noreplace) %{_sysconfdir}/rygel.conf
%dir %{_libdir}/rygel-2.8
%dir %{_libdir}/rygel-2.8/engines
%dir %{_libdir}/rygel-2.8/plugins

%files devel -f %{_builddir}/%{name}-devel.files

%files localsearch -f %{_builddir}/%{name}-localsearch.files
