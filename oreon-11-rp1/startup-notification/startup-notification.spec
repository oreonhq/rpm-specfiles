# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 3c391f7e930c583095045cd2d10eb73a64f085c7fde9d260f2652c7cb3cfbe4a
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: startup-notification
Version: 0.12
Release: 1%{?dist}
Summary: Library for tracking application startup
License: LGPL-2.0-or-later AND MIT
URL: http://www.freedesktop.org/Software/startup-notification
Source0: https://www.freedesktop.org/software/startup-notification/releases/startup-notification-%{version}.tar.gz

BuildRequires: oreon-rpm-macros
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: make
BuildRequires: patchelf
BuildRequires: pkgconfig(x11)
BuildRequires: pkgconfig(xt)
BuildRequires: pkgconfig(xcb)
BuildRequires: pkgconfig(xcb-aux)
BuildRequires: pkgconfig(xcb-event)
BuildRequires: pkgconfig(x11-xcb)

%description
This package contains libstartup-notification which implements a
startup notification protocol. Using this protocol a desktop
environment can track the launch of an application and provide
feedback such as a busy cursor, among other features.

%package devel
Summary: Development portions of startup-notification
Requires: startup-notification%{?_isa} = %{version}-%{release}

%description devel
Header files and development files for libstartup-notification.

%prep
%oreon_sha256
%autosetup -p1
cp -f %{_rpmconfigdir}/oreon/config.guess %{_rpmconfigdir}/oreon/config.sub .

%build
%oreon_configure \
  --disable-static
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

%files -f %{_builddir}/%{name}.files
%license COPYING
%doc AUTHORS NEWS

%files devel -f %{_builddir}/%{name}-devel.files

%changelog
%autochangelog
