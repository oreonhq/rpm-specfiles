# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash bad10f3c553a0e1854649ab59c5b2434da22ca1a54ae6138f1f53961567e1ab7
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: gcr3
Version: 3.41.2
Release: 1%{?dist}
Summary: Certificate and crypto UI library for GTK 3 (gcr 3.x)
License: LGPL-2.0-or-later
URL: https://download.gnome.org
Source0: https://download.gnome.org/sources/gcr/3.41/gcr-%{version}.tar.xz

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: patchelf
BuildRequires: gettext
BuildRequires: vala
BuildRequires: pkgconfig(gio-2.0) >= 2.44
BuildRequires: pkgconfig(gio-unix-2.0) >= 2.44
BuildRequires: pkgconfig(glib-2.0) >= 2.44
BuildRequires: pkgconfig(gmodule-no-export-2.0) >= 2.44
BuildRequires: pkgconfig(gobject-2.0) >= 2.44
BuildRequires: pkgconfig(gobject-introspection-1.0)
BuildRequires: pkgconfig(gthread-2.0) >= 2.44
BuildRequires: pkgconfig(gtk+-3.0) >= 3.22
BuildRequires: pkgconfig(libgcrypt) >= 1
BuildRequires: pkgconfig(libsystemd)
BuildRequires: pkgconfig(p11-kit-1) >= 0.19.0
BuildRequires: pkgconfig(systemd)
BuildRequires: /usr/bin/gi-docgen
BuildRequires: openssh-clients
BuildRequires: pkgconfig(libsecret-1)
%endif

%description
GCR 3 displays certificates, crypto UI and key stores for GTK 3
applications, and includes the gck PKCS#11 wrapper. It installs next to gcr 4.

%package -n libgcr-base-3
Summary: Non-GUI part of gcr 3

%description -n libgcr-base-3
The gcr-base-3 library, which does not depend on GTK.

%package devel
Summary: Development files for gcr 3
Requires: gcr3%{?_isa} = %{version}-%{release}
Requires: libgcr-base-3%{?_isa} = %{version}-%{release}

%description devel
Headers, pkg-config files and GObject introspection data for gcr 3 and gck.

%prep
%oreon_sha256
%autosetup -n gcr-%{version} -p1

%build
%oreon_meson -Dssh_agent=false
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
    "libgcr-base-3": ["/libgcr-base-3.so.", "/gcr-base-3.so."],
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

%files -n libgcr-base-3 -f %{_builddir}/libgcr-base-3.files
