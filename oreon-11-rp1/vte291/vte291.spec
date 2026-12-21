# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash eb3cfccf16d394956ab3f339115aa20b0c736ffbd279daf980a660deb70f985d
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: vte291
Version: 0.84.3
Release: 1%{?dist}
Summary: GTK terminal emulator library
License: GPL-3.0-or-later AND LGPL-3.0-or-later AND MIT AND X11 AND CC-BY-4.0
URL: https://wiki.gnome.org/Apps/Terminal/VTE
Source0: https://download.gnome.org/sources/vte/0.84/vte-%{version}.tar.xz

Requires: vte-profile
Provides: bundled(fast_float)
Provides: bundled(simdutf)

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: gcc-c++
BuildRequires: glibc-devel
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: patchelf
BuildRequires: gettext
BuildRequires: gi-docgen
BuildRequires: gperf
BuildRequires: systemd-rpm-macros
BuildRequires: vala
BuildRequires: gcc-c++
BuildRequires: pkgconfig(glib-2.0) >= 2.72.0
BuildRequires: pkgconfig(gio-2.0) >= 2.72.0
BuildRequires: pkgconfig(gobject-2.0)
BuildRequires: pkgconfig(gtk+-3.0) >= 3.24.0
BuildRequires: pkgconfig(gtk4) >= 4.14.0
BuildRequires: pkgconfig(pango) >= 1.22.0
BuildRequires: pkgconfig(cairo)
BuildRequires: pkgconfig(cairo-gobject)
BuildRequires: pkgconfig(fribidi) >= 1.0.0
BuildRequires: pkgconfig(gnutls) >= 3.2.7
BuildRequires: pkgconfig(icu-uc) >= 4.8
BuildRequires: pkgconfig(libpcre2-8) >= 10.21
BuildRequires: pkgconfig(liblz4) >= 1.9
BuildRequires: pkgconfig(libsystemd) >= 220
BuildRequires: pkgconfig(fmt) >= 11.0.0
BuildRequires: pkgconfig(gobject-introspection-1.0)
%endif

%description
VTE is a library implementing a terminal emulator widget for GTK+. VTE
is mainly used in gnome-terminal, but can also be used to embed a
console/terminal in games, editors, IDEs, etc.

%package gtk4
Summary: GTK4 terminal emulator library
License: LGPL-3.0-or-later AND MIT AND X11
Requires: vte291%{?_isa} = %{version}-%{release}

%description gtk4
VTE is a library implementing a terminal emulator widget for GTK 4. VTE
is mainly used in gnome-terminal, but can also be used to embed a
console/terminal in games, editors, IDEs, etc.

%package devel
Summary: Development files for GTK+ 3 vte291
License: GPL-3.0-or-later AND LGPL-3.0-or-later
Requires: vte291%{?_isa} = %{version}-%{release}

%description devel
The vte291-devel package contains libraries and header files for
developing GTK+ 3 applications that use vte291.

%package gtk4-devel
Summary: Development files for GTK 4 vte291
License: GPL-3.0-or-later AND LGPL-3.0-or-later
Requires: vte291-gtk4%{?_isa} = %{version}-%{release}
Requires: vte291-devel%{?_isa} = %{version}-%{release}

%description gtk4-devel
The vte291-gtk4-devel package contains libraries and header files for
developing GTK 4 applications that use vte291.

%package -n vte-profile
Summary: Profile script for VTE terminal emulator library
License: GPL-3.0-or-later

%description -n vte-profile
The vte-profile package contains a profile.d script for the VTE terminal
emulator library.

%prep
%oreon_sha256
%autosetup -n vte-%{version} -p1

%build
%oreon_meson -Ddocs=true -Dgtk3=true -Dgtk4=true
%oreon_meson_build

%install
%oreon_meson_install
rm -f %{buildroot}%{_libdir}/*.la
rm -f %{buildroot}%{_datadir}/applications/org.gnome.Vte.App.Gtk3.desktop
rm -f %{buildroot}%{_datadir}/applications/org.gnome.Vte.App.Gtk4.desktop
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
targets = {k: [] for k in ('main', 'gtk4', 'devel', 'gtk4-devel', 'profile')}
for src, suffix in (('main', '.files'), ('devel', '-devel.files')):
    for line in Path(base + suffix).read_text().splitlines():
        item = line.split()[-1] if line else ''
        if '/etc/profile.d/' in item or 'vte-urlencode-cwd' in item:
            targets['profile'].append(line)
            continue
        dest = src
        if src == 'main' and any(x in item for x in ('/bin/vte-', '/share/doc/vte', '/share/glade/', '/share/vala/', '/share/gir-1.0/')):
            dest = 'devel'
        if 'gtk4' in item or 'Vte-3.91' in item:
            dest = 'gtk4' if dest == 'main' else 'gtk4-devel'
        targets[dest].append(line)
names = {'main': '.files', 'devel': '-devel.files', 'gtk4': '-gtk4.files', 'gtk4-devel': '-gtk4-devel.files', 'profile': '-profile.files'}
for k, lines in targets.items():
    Path(base + names[k]).write_text('\n'.join(lines) + ('\n' if lines else ''))
PY

%files -f %{_builddir}/%{name}.files
%license COPYING.LGPL3 COPYING.XTERM
%doc README.md

%files gtk4 -f %{_builddir}/%{name}-gtk4.files

%files devel -f %{_builddir}/%{name}-devel.files
%license COPYING.GPL3 COPYING.CC-BY-4-0

%files gtk4-devel -f %{_builddir}/%{name}-gtk4-devel.files

%files -n vte-profile -f %{_builddir}/%{name}-profile.files
%license COPYING.GPL3
