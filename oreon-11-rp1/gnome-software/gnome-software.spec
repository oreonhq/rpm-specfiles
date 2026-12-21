# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 6501b1d7e499bfb8009f08efa3339ca6369bc38ee335cc3dfb67da7b2ab71289
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: gnome-software
Version: 51.1
Release: 1%{?dist}
Summary: A software center for GNOME
License: GPL-2.0-or-later
URL: https://apps.gnome.org/Software/
Source0: https://download.gnome.org/sources/gnome-software/51/gnome-software-%{version}.tar.xz

Requires: appstream
Requires: epiphany-runtime
Requires: flatpak
Requires: fwupd
Requires: glib2
Requires: gnome-app-list
Requires: gnome-menus
Requires: gsettings-desktop-schemas
Requires: gtk4
Requires: json-glib
Requires: iso-codes
Requires: libadwaita
Requires: librsvg
Requires: libxmlb
Recommends: PackageKit

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: patchelf
BuildRequires: docbook-style-xsl
BuildRequires: desktop-file-utils
BuildRequires: gettext
BuildRequires: git-core
BuildRequires: gtk-doc
BuildRequires: itstool
BuildRequires: libxslt
BuildRequires: systemd
BuildRequires: pkgconfig(appstream)
BuildRequires: pkgconfig(flatpak)
BuildRequires: pkgconfig(fwupd)
BuildRequires: pkgconfig(gdk-pixbuf-2.0)
BuildRequires: pkgconfig(gio-unix-2.0)
BuildRequires: pkgconfig(glib-2.0)
BuildRequires: pkgconfig(gmodule-2.0)
BuildRequires: pkgconfig(gsettings-desktop-schemas)
BuildRequires: pkgconfig(gtk4)
BuildRequires: pkgconfig(gudev-1.0)
BuildRequires: pkgconfig(json-glib-1.0)
BuildRequires: pkgconfig(libadwaita-1)
BuildRequires: pkgconfig(libsoup-3.0)
BuildRequires: pkgconfig(malcontent-0)
BuildRequires: pkgconfig(ostree-1)
BuildRequires: pkgconfig(packagekit-glib2)
BuildRequires: pkgconfig(polkit-gobject-1)
BuildRequires: pkgconfig(rpm)
BuildRequires: pkgconfig(sysprof-capture-4)
BuildRequires: pkgconfig(xmlb)
%endif

%description
GNOME Software is an application that makes it easy to add, remove and update
software in GNOME. It uses AppStream metadata to show rich information about
applications, and supports PackageKit, Flatpak and fwupd.

%package devel
Summary: Development files for %{name}
Requires: %{name}%{?_isa} = %{version}-%{release}

%description devel
The %{name}-devel package contains libraries and header files for
developing applications that use %{name}.

%prep
%oreon_sha256
%autosetup -p1

%build
%oreon_meson -Dsnap=false -Dmalcontent=true -Dgudev=true -Dpackagekit=true -Dpackagekit_autoremove=true -Dexternal_appstream=false -Drpm_ostree=false -Dwebapps=true -Dhardcoded_foss_webapps=true -Dhardcoded_proprietary_webapps=false -Ddkms=false -Dtests=false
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

%files -f %{_builddir}/%{name}.files
%license COPYING
%doc AUTHORS NEWS README.md
%dir %{_libdir}/gnome-software
%dir %{_libdir}/gnome-software/plugins-23
%dir %{_datadir}/swcatalog
%dir %{_datadir}/swcatalog/xml

%files devel -f %{_builddir}/%{name}-devel.files
