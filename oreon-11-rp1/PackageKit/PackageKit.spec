# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 46ebdecfe6195c0e0a34501fbf4c34c833bc7003ccb080190b16b61739cd08a7
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: PackageKit
Version: 1.4.1
Release: 3%{?dist}
Summary: Package management service
License: GPL-2.0-or-later AND LGPL-2.1-or-later
URL: https://github.com/PackageKit/PackageKit
Source0: https://github.com/PackageKit/PackageKit/archive/refs/tags/v%{version}.tar.gz
Patch0: 0001-polkit-allow-admin-package-management.patch

BuildRequires: oreon-rpm-macros
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: patchelf
BuildRequires: gcc-c++
BuildRequires: gettext
BuildRequires: pkgconfig(bash-completion)
BuildRequires: pkgconfig(glib-2.0) >= 2.76
BuildRequires: pkgconfig(gio-2.0)
BuildRequires: pkgconfig(gio-unix-2.0)
BuildRequires: pkgconfig(gmodule-2.0)
BuildRequires: pkgconfig(gobject-2.0)
BuildRequires: pkgconfig(libdnf5) >= 5.4.3.0
BuildRequires: pkgconfig(sdbus-c++)
BuildRequires: pkgconfig(rpm) >= 4.20
BuildRequires: pkgconfig(jansson) >= 2.8
BuildRequires: pkgconfig(sqlite3)
BuildRequires: pkgconfig(polkit-gobject-1) >= 0.114
BuildRequires: pkgconfig(libsystemd) >= 213
BuildRequires: pkgconfig(systemd)
BuildRequires: pkgconfig(gobject-introspection-1.0)
BuildRequires: pkgconfig(vapigen)

Requires: libdnf5-plugin-appstream%{?_isa}
Requires: polkit

%description
Package management service

%package devel
Summary: Package management service
Requires: PackageKit%{?_isa} = %{version}-%{release}

%description devel
Package management service

%prep
%oreon_sha256
%autosetup -n PackageKit-%{version} -p1

%build
%oreon_meson -Dpackaging_backend=dnf5 -Dgstreamer_plugin=false -Dgtk_module=false -Dcron=false -Dpython_backend=false -Dman_pages=false -Ddaemon_tests=false -Dgtk_doc=false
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

%files -f %{_builddir}/%{name}.files
%license COPYING

%files devel -f %{_builddir}/%{name}-devel.files

%changelog
%autochangelog
