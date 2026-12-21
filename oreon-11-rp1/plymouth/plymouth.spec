# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 6ee1068216c5047923fabf0f6aa583e9d77cab383077358df3fc22f2ee398bb0

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           plymouth
Version:        26.134.222
Release:        1%{?dist}
Summary:        Graphical boot animation and logger
License:        GPL-2.0-or-later
URL:            https://www.freedesktop.org/wiki/Software/Plymouth
Source0:        https://www.freedesktop.org/software/plymouth/releases/%{name}-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  gcc
BuildRequires:  meson
BuildRequires:  ninja-build
BuildRequires:  pkgconf
BuildRequires:  gettext
BuildRequires:  libpng-devel
BuildRequires:  freetype-devel
BuildRequires:  libdrm-devel
BuildRequires:  systemd-devel
BuildRequires:  libevdev-devel
BuildRequires:  libxkbcommon-devel
BuildRequires:  xkeyboard-config
BuildRequires:  systemd-rpm-macros
BuildRequires:  systemd
BuildRequires:  oreon-logos

%description
Plymouth provides an attractive graphical boot animation in place of the text
messages that normally get shown during boot.

%package system-theme
Summary:        Plymouth default system theme
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       oreon-logos

%description system-theme
Default Plymouth theme for Oreon.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description devel
Development files for %{name}.

%prep
%oreon_sha256
%autosetup -p1

%build
%meson \
  -Dlogo=%{_datadir}/pixmaps/system-logo-white.png \
  -Dtracing=false \
  -Dpango=disabled \
  -Dgtk=disabled \
  -Ddocs=false
%meson_build

%install
%meson_install
find %{buildroot} -name '*.a' -o -name '*.la' -delete
%oreon_autosplit

%ldconfig_scriptlets

%oreon_files
%license COPYING

%files system-theme

%oreon_files devel

%changelog
%autochangelog
