# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 53a6fb2b190ad37c5986caed3e98bede7c3c602399ee4f93c8fc054303d76dab
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: libnma
Version: 1.10.6
Release: 1%{?dist}
Summary: libnma
License: GPL-2.0-or-later AND LGPL-2.1-or-later
URL: https://download.gnome.org
Source0: https://download.gnome.org/sources/libnma/1.10/libnma-%{version}.tar.xz

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: patchelf
BuildRequires: gettext
BuildRequires: vala
BuildRequires: gtk-doc
BuildRequires: pkgconfig(gio-2.0) >= 2.38
BuildRequires: pkgconfig(gmodule-export-2.0)
BuildRequires: pkgconfig(gobject-introspection-1.0) >= 0.9.6
BuildRequires: pkgconfig(gtk+-3.0) >= 3.12
BuildRequires: pkgconfig(gtk4) >= 4.0
BuildRequires: pkgconfig(iso-codes)
BuildRequires: pkgconfig(libnm) >= 1.7
BuildRequires: pkgconfig(mobile-broadband-provider-info)
BuildRequires: pkgconfig(gcr-4) >= 3.92
BuildRequires: pkgconfig(gck-2) >= 3.92
%endif

%description
libnma

%package -n libnma-gtk4
Summary: libnma-gtk4

%description -n libnma-gtk4
libnma-gtk4

%package devel
Summary: libnma
Requires: libnma%{?_isa} = %{version}-%{release}
Requires: libnma-gtk4%{?_isa} = %{version}-%{release}

%description devel
libnma

%prep
%oreon_sha256
%autosetup -p1

%build
%oreon_meson -Dlibnma_gtk4=true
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
    "libnma-gtk4": ["/libnma-gtk4.so.", "/nma-gtk4.so."],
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

%files -n libnma-gtk4 -f %{_builddir}/libnma-gtk4.files
