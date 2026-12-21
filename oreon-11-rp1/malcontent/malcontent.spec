# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash e581a0a1859cfd38ebb1aade3adce2592f53771560b1ab704dcd6e2afda8be24
%global source1_hash 469de2d445bf54880f652f4b6dc95c7cdf6f5502c35524a45b2122d70d47ebc2
%global source2_hash bae41e65e2216c93618cd48cad97c1ac682ac0c5ebed75137e5170b630a0a378
%global source3_hash 06dc0f8533fdfd6fa6acd96c76e2782a97ebbea9bb55fb7b82356dc065a21dcb
%global source4_hash d156e4aaf95008f1a7a86f1f14130c1c7e1a8aa772d4e4924715edd9e521e67c
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}
%global gvdb_commit 466fc22016cf0981424e7121557611942191992f

Name: malcontent
Version: 0.14.0
Release: 1%{?dist}
Summary: Parental controls and app filtering for GNOME
License: GPL-2.0-or-later AND LGPL-2.1-or-later
URL: https://gitlab.freedesktop.org/pwithnall/malcontent
Source0: https://gitlab.freedesktop.org/pwithnall/malcontent/-/archive/%{version}/malcontent-%{version}.tar.gz
Source1: https://www.corpit.ru/mjt/tinycdb/tinycdb-0.81.tar.gz
Source2: https://gitlab.gnome.org/GNOME/gvdb/-/archive/%{gvdb_commit}/gvdb-%{gvdb_commit}.tar.gz
Source3: https://gitlab.gnome.org/pwithnall/libgsystemservice/-/archive/0.3.0/libgsystemservice-0.3.0.tar.gz
Source4: https://gitlab.gnome.org/pwithnall/libglib-testing/-/archive/0.1.1/libglib-testing-0.1.1.tar.gz

Provides: bundled(tinycdb) = 0.81
Provides: bundled(gvdb)
Provides: bundled(libgsystemservice) = 0.3.0
Requires: polkit
Requires: accountsservice
Requires(post): systemd

BuildRequires: oreon-rpm-macros
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: patchelf
BuildRequires: gettext
BuildRequires: itstool
BuildRequires: yelp-tools
BuildRequires: desktop-file-utils
BuildRequires: gi-docgen
BuildRequires: gtk-doc
BuildRequires: glib2-devel
BuildRequires: pam-devel
BuildRequires: pkgconfig(accountsservice)
BuildRequires: pkgconfig(appstream) >= 0.12.10
BuildRequires: pkgconfig(dbus-1)
BuildRequires: pkgconfig(flatpak)
BuildRequires: pkgconfig(gio-2.0) >= 2.62
BuildRequires: pkgconfig(gio-unix-2.0) >= 2.62
BuildRequires: pkgconfig(glib-2.0) >= 2.62
BuildRequires: pkgconfig(gnome-desktop-4)
BuildRequires: pkgconfig(gobject-2.0) >= 2.62
BuildRequires: pkgconfig(gobject-introspection-1.0)
BuildRequires: pkgconfig(gtk4) >= 4.12
BuildRequires: pkgconfig(json-glib-1.0)
BuildRequires: pkgconfig(libadwaita-1) >= 1.6
BuildRequires: pkgconfig(libsoup-3.0)
BuildRequires: pkgconfig(polkit-gobject-1) >= 124
BuildRequires: pkgconfig(systemd)

%description
Parental controls and app filtering for GNOME

%package devel
Summary: Parental controls and app filtering for GNOME
Requires: malcontent%{?_isa} = %{version}-%{release}

%description devel
Parental controls and app filtering for GNOME

%prep
%oreon_sha256
echo '%{source1_hash}  %{SOURCE1}' | sha256sum -c -
echo '%{source2_hash}  %{SOURCE2}' | sha256sum -c -
echo '%{source3_hash}  %{SOURCE3}' | sha256sum -c -
echo '%{source4_hash}  %{SOURCE4}' | sha256sum -c -
%autosetup -p1
tar -xf %{SOURCE1} -C subprojects
cp subprojects/packagefiles/tinycdb/meson.build subprojects/tinycdb-0.81/
mkdir -p subprojects/gvdb subprojects/libgsystemservice subprojects/libglib-testing
tar -xf %{SOURCE2} -C subprojects/gvdb --strip-components=1
tar -xf %{SOURCE3} -C subprojects/libgsystemservice --strip-components=1
tar -xf %{SOURCE4} -C subprojects/libglib-testing --strip-components=1

%build
%oreon_meson -Dui=enabled -Dinstalled_tests=false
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

%post
systemd-sysusers %{_sysusersdir}/malcontent-timerd.conf %{_sysusersdir}/malcontent-webd.conf %{_sysusersdir}/malcontent-timer-extension-agent.conf >/dev/null 2>&1 || :

%files -f %{_builddir}/%{name}.files
%license COPYING COPYING-DOCS

%files devel -f %{_builddir}/%{name}-devel.files

%changelog
%autochangelog
