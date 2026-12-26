# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 8ce6fec464c309d6413869b19bc7bc6e80491c36c9a7cb0bd03332712d5d2381
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: udisks2
Version: 2.12.1
Release: 1%{?dist}
Summary: Disk management daemon and D-Bus interface
License: GPL-2.0-or-later AND LGPL-2.0-or-later
URL: https://github.com/storaged-project/udisks
Source0: https://github.com/storaged-project/udisks/releases/download/udisks-%{version}/udisks-%{version}.tar.bz2

Requires: libblockdev
Requires: polkit
Requires: dbus
Requires: util-linux
Requires: systemd-udev
Recommends: btrfs-progs
Recommends: dosfstools
Recommends: e2fsprogs
Recommends: exfatprogs
Recommends: f2fs-tools
Recommends: ntfs-3g
Recommends: ntfsprogs
Recommends: xfsprogs

BuildRequires: oreon-rpm-macros
BuildRequires: systemd-rpm-macros
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: make
BuildRequires: patchelf
BuildRequires: gettext
BuildRequires: gcc-c++
BuildRequires: libxslt
BuildRequires: docbook-style-xsl
BuildRequires: pkgconfig(glib-2.0) >= 2.68
BuildRequires: pkgconfig(gio-unix-2.0) >= 2.50
BuildRequires: pkgconfig(polkit-gobject-1) >= 0.102
BuildRequires: pkgconfig(polkit-agent-1) >= 0.102
BuildRequires: pkgconfig(gudev-1.0) >= 165
BuildRequires: pkgconfig(udev)
BuildRequires: pkgconfig(gmodule-2.0)
BuildRequires: pkgconfig(blockdev) >= 3.4
BuildRequires: pkgconfig(blkid)
BuildRequires: pkgconfig(mount) >= 2.30
BuildRequires: pkgconfig(uuid)
BuildRequires: pkgconfig(libsystemd) >= 209
BuildRequires: pkgconfig(libacl)
BuildRequires: pkgconfig(gobject-introspection-1.0)

%description
Disk management daemon and D-Bus interface

%package devel
Summary: Disk management daemon and D-Bus interface
Requires: udisks2%{?_isa} = %{version}-%{release}

%description devel
Disk management daemon and D-Bus interface

%prep
%oreon_sha256
%autosetup -n udisks-%{version} -p1

%build
%oreon_configure \
  --disable-static \
  --disable-smart \
  --disable-gtk-doc
%oreon_make

%install
%oreon_make_install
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

%post
%systemd_post udisks2.service

%preun
%systemd_preun udisks2.service

%postun
%systemd_postun_with_restart udisks2.service

%files -f %{_builddir}/%{name}.files
%license COPYING

%files devel -f %{_builddir}/%{name}-devel.files

%changelog
%autochangelog
