# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash dfe7adc5876ef0670e7eba2907799bdbb8875ce58bb4208e1a52169bd16a47ca
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: gnome-keyring
Version: 51.1
Release: 1%{?dist}
Summary: Framework for managing passwords and other secrets
License: GPL-2.0-or-later AND LGPL-2.1-or-later
URL: https://wiki.gnome.org/Projects/GnomeKeyring
Source0: https://download.gnome.org/sources/gnome-keyring/51/gnome-keyring-%{version}.tar.xz

Requires: gcr3
Requires: openssh-clients
Requires: p11-kit

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: python3
BuildRequires: gettext
BuildRequires: libxslt
BuildRequires: docbook-dtds
BuildRequires: docbook-style-xsl
BuildRequires: intltool
BuildRequires: libgcrypt-devel
BuildRequires: libselinux-devel
BuildRequires: pam-devel
BuildRequires: systemd-rpm-macros
BuildRequires: openssh-clients
BuildRequires: pkgconfig(gck-1) >= 3.3.4
BuildRequires: pkgconfig(gcr-base-3) >= 3.27.90
BuildRequires: pkgconfig(gio-2.0)
BuildRequires: pkgconfig(gio-unix-2.0)
BuildRequires: pkgconfig(glib-2.0)
BuildRequires: pkgconfig(gmodule-no-export-2.0)
BuildRequires: pkgconfig(gobject-2.0)
BuildRequires: pkgconfig(libcap-ng)
BuildRequires: pkgconfig(libsystemd)
BuildRequires: pkgconfig(systemd)
BuildRequires: pkgconfig(p11-kit-1)
%endif

%description
The gnome-keyring session daemon manages passwords and other types of secrets for the user, storing them encrypted with a main password. Applications can use the gnome-keyring library to integrate with the keyring.

%package pam
Summary: PAM module for unlocking keyrings
License: LGPL-2.1-or-later
Requires: gnome-keyring%{?_isa} = %{version}-%{release}
Requires: pam

%description pam
The gnome-keyring-pam package contains a PAM module that can automatically
unlock the login keyring when the user logs in.

%prep
%oreon_sha256
%autosetup -p1

%build
%oreon_meson -Dpam=true -Dsystemd=enabled -Dssh-agent=true -Dpkcs11-config=%{_datadir}/p11-kit/modules
%oreon_meson_build

%install
%oreon_meson_install
rm -f %{buildroot}%{_libdir}/*.la
%oreon_filelist
python3 - %{_builddir}/%{name}.files << 'PY'
import sys
from pathlib import Path
main = Path(sys.argv[1])
keep = []
moved = []
for line in main.read_text().splitlines():
    item = line.split()[-1] if line else ''
    if item.endswith('/security/pam_gnome_keyring.so'):
        moved.append(line)
    else:
        keep.append(line)
main.write_text('\n'.join(keep) + ('\n' if keep else ''))
Path(str(main.parent / 'gnome-keyring-pam.files')).write_text('\n'.join(moved) + ('\n' if moved else ''))
PY

%post
%systemd_user_post gnome-keyring-daemon.service

%preun
%systemd_user_preun gnome-keyring-daemon.service

%files -f %{_builddir}/%{name}.files
%license COPYING COPYING.LIB
%doc NEWS README

%files pam -f %{_builddir}/gnome-keyring-pam.files
