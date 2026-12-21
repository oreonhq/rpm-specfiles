# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 5195c4f60542a953ab6ebd288f3785b8e7746292d8c167e0c99d353438a184d1
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: gnome-session
Version: 51.0
Release: 1%{?dist}
Summary: GNOME session manager
License: GPL-2.0-or-later
URL: https://gitlab.gnome.org/GNOME/gnome-session
Source0: https://download.gnome.org/sources/gnome-session/51/gnome-session-%{version}.tar.xz

Requires: dconf
Requires: gsettings-desktop-schemas
Requires: dbus
Requires: shared-mime-info

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: python3
BuildRequires: gettext
BuildRequires: xmlto
BuildRequires: libxslt
BuildRequires: docbook-style-xsl
BuildRequires: pkgconfig(gio-2.0) >= 2.46
BuildRequires: pkgconfig(gio-unix-2.0)
BuildRequires: pkgconfig(glib-2.0) >= 2.46
BuildRequires: pkgconfig(gnome-desktop-4)
BuildRequires: pkgconfig(libsystemd) >= 209
BuildRequires: pkgconfig(systemd) >= 242
BuildRequires: systemd-rpm-macros
%endif

%description
gnome-session is the session manager of the GNOME desktop. It starts the core session components, restores sessions and handles logout, shutdown and inhibition.

%package wayland-session
Summary: Desktop files for the GNOME Wayland session
Requires: gnome-session%{?_isa} = %{version}-%{release}
Requires: gnome-shell
Requires: xwayland

%description wayland-session
This package contains the session desktop file for running GNOME on Wayland.

%prep
%oreon_sha256
%autosetup -p1

%build
%oreon_meson
%oreon_meson_build

%install
%oreon_meson_install
%oreon_filelist
python3 - %{_builddir}/%{name}.files << 'PY'
import sys
from pathlib import Path
main = Path(sys.argv[1])
keep = []
moved = []
for line in main.read_text().splitlines():
    item = line.split()[-1] if line else ''
    if '/wayland-sessions/' in item:
        moved.append(line)
    else:
        keep.append(line)
main.write_text('\n'.join(keep) + ('\n' if keep else ''))
Path(str(main.parent / 'gnome-session-wayland-session.files')).write_text('\n'.join(moved) + ('\n' if moved else ''))
PY

%files -f %{_builddir}/%{name}.files
%license COPYING
%doc NEWS

%files wayland-session -f %{_builddir}/gnome-session-wayland-session.files
