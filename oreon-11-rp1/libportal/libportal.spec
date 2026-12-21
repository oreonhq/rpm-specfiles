# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash de801ee349ed3c255a9af3c01b1a401fab5b3fc1c35eb2fd7dfb35d4b8194d7f

Name: libportal
Version: 0.9.1
Release: 1%{?dist}
Summary: Flatpak portal library
License: LGPL-3.0-or-later
URL: https://github.com/flatpak/libportal
Source0: https://github.com/flatpak/libportal/releases/download/%{version}/libportal-%{version}.tar.xz
Patch0: 796053d2eebe4532aad6bd3fd80cdf3b197806ec.patch
Patch1: pid_t.patch

BuildRequires: oreon-rpm-macros
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: gcc
BuildRequires: gcc-c++
BuildRequires: pkgconfig
BuildRequires: gi-docgen
BuildRequires: gobject-introspection
BuildRequires: vala
BuildRequires: pkgconfig(gio-2.0)
BuildRequires: pkgconfig(gio-unix-2.0)
BuildRequires: pkgconfig(gtk+-3.0)
BuildRequires: pkgconfig(gtk4)
BuildRequires: qt6-qtbase-devel
BuildRequires: qt6-qtbase-private-devel

%description
libportal provides GIO-style async APIs for the XDG desktop portals.

%package devel
Summary: Development files for %{name}
Requires: %{name}%{?_isa} = %{version}-%{release}
%description devel
%{summary}.

%package gtk3
Summary: GTK 3 backend for %{name}
Requires: %{name}%{?_isa} = %{version}-%{release}
%description gtk3
%{summary}.

%package gtk3-devel
Summary: Development files for %{name}-gtk3
Requires: %{name}-gtk3%{?_isa} = %{version}-%{release}
Requires: %{name}-devel%{?_isa} = %{version}-%{release}
Requires: pkgconfig(gtk+-3.0)
%description gtk3-devel
%{summary}.

%package gtk4
Summary: GTK 4 backend for %{name}
Requires: %{name}%{?_isa} = %{version}-%{release}
%description gtk4
%{summary}.

%package gtk4-devel
Summary: Development files for %{name}-gtk4
Requires: %{name}-gtk4%{?_isa} = %{version}-%{release}
Requires: %{name}-devel%{?_isa} = %{version}-%{release}
Requires: pkgconfig(gtk4)
%description gtk4-devel
%{summary}.

%package qt6
Summary: Qt 6 backend for %{name}
Requires: %{name}%{?_isa} = %{version}-%{release}
%description qt6
%{summary}.

%package qt6-devel
Summary: Development files for %{name}-qt6
Requires: %{name}-qt6%{?_isa} = %{version}-%{release}
Requires: %{name}-devel%{?_isa} = %{version}-%{release}
Requires: qt6-qtbase-devel%{?_isa}
%description qt6-devel
%{summary}.

%prep
%oreon_sha256
%autosetup -n libportal-%{version} -p1

%build
%meson \
  -Dbackend-gtk3=enabled \
  -Dbackend-gtk4=enabled \
  -Dbackend-qt5=disabled \
  -Dbackend-qt6=enabled
%meson_build

%install
%meson_install
%oreon_autosplit 'gtk3-devel:%{_libdir}/libportal-gtk3.so' 'gtk3-devel:%{_libdir}/pkgconfig/libportal-gtk3.pc' 'gtk3-devel:%{_datadir}/gir-1.0/XdpGtk3-1.0.gir' 'gtk3-devel:%{_datadir}/vala/vapi/libportal-gtk3.*' 'gtk3:%{_libdir}/libportal-gtk3.so.*' 'gtk3:%{_libdir}/girepository-1.0/XdpGtk3-1.0.typelib' 'gtk4-devel:%{_libdir}/libportal-gtk4.so' 'gtk4-devel:%{_libdir}/pkgconfig/libportal-gtk4.pc' 'gtk4-devel:%{_datadir}/gir-1.0/XdpGtk4-1.0.gir' 'gtk4-devel:%{_datadir}/vala/vapi/libportal-gtk4.*' 'gtk4:%{_libdir}/libportal-gtk4.so.*' 'gtk4:%{_libdir}/girepository-1.0/XdpGtk4-1.0.typelib' 'qt6-devel:%{_includedir}/libportal-qt6' 'qt6-devel:%{_libdir}/libportal-qt6.so' 'qt6-devel:%{_libdir}/pkgconfig/libportal-qt6.pc' 'qt6:%{_libdir}/libportal-qt6.so.*'

%check
%meson_test

%ldconfig_scriptlets
%ldconfig_scriptlets gtk3
%ldconfig_scriptlets gtk4
%ldconfig_scriptlets qt6

%oreon_files
%license COPYING
%doc NEWS README.md

%oreon_files devel

%oreon_files gtk3

%oreon_files gtk3-devel

%oreon_files gtk4

%oreon_files gtk4-devel

%oreon_files qt6

%oreon_files qt6-devel

%changelog
%autochangelog
