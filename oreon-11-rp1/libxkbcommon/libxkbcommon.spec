# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash b50339154ec5351fe985cfa874cd3367e1e656b2688a1f23f3ed856fbb94d6f2

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

%global tarball_name xkbcommon

Name: libxkbcommon
Version: 1.13.3
Release: 1%{?dist}
Summary: X.Org X11 XKB parsing library
License: MIT AND X11 AND MIT-CMU
URL: https://xkbcommon.org
Source0: https://github.com/xkbcommon/libxkbcommon/archive/refs/tags/%{tarball_name}-%{version}.tar.gz

BuildRequires: oreon-rpm-macros
BuildRequires: gcc
BuildRequires: meson
BuildRequires: byacc >= 2.0.20260126-4
BuildRequires: flex
BuildRequires: bison
BuildRequires: xorg-x11-proto-devel
BuildRequires: libX11-devel
BuildRequires: xkeyboard-config-devel
BuildRequires: pkgconfig(xcb-xkb) >= 1.10
BuildRequires: pkgconfig(libxml-2.0)
BuildRequires: xorg-server
BuildRequires: xkbcomp
BuildRequires: setxkbmap

Requires: xkeyboard-config

%description
%{name} is the X.Org library for compiling XKB maps into formats usable by
the X Server or other display servers.

%package devel
Summary: X.Org X11 XKB parsing development package
Requires: %{name}%{?_isa} = %{version}-%{release}
Requires: pkgconfig
Provides: pkgconfig(xkbcommon) = %{version}
Provides: pkgconfig(xkbregistry) = %{version}

%description devel
X.Org X11 XKB parsing development package

%package x11
Summary: X.Org X11 XKB keymap creation library
Requires: %{name}%{?_isa} = %{version}-%{release}

%description x11
%{name}-x11 is the X.Org library for creating keymaps by querying the X
server.

%package x11-devel
Summary: X.Org X11 XKB keymap creation library
Requires: %{name}-x11%{?_isa} = %{version}-%{release}
Requires: %{name}-devel%{?_isa} = %{version}-%{release}
Requires: pkgconfig
Requires: pkgconfig(xcb)
Requires: pkgconfig(xcb-xkb)
Provides: pkgconfig(xkbcommon-x11) = %{version}

%description x11-devel
X.Org X11 XKB keymap creation library development package

%package utils
Summary: X.Org X11 XKB parsing utilities
Requires: %{name}%{?_isa} = %{version}-%{release}

%description utils
%{name}-utils is a set of utilities to analyze and test XKB parsing.

%package x11-utils
Summary: X.Org X11 XKB parsing utilities
Requires: %{name}%{?_isa} = %{version}-%{release}
Requires: %{name}-x11%{?_isa} = %{version}-%{release}
Requires: %{name}-utils%{?_isa} = %{version}-%{release}

%description x11-utils
%{name}-x11-utils is a set of X11 utilities to analyze and test XKB parsing.

%prep
%oreon_sha256

%autosetup -n %{name}-%{tarball_name}-%{version} -p1

%build
%meson \
  -Denable-docs=false \
  -Denable-x11=true \
  -Denable-wayland=false \
  %{nil}
%meson_build

%install
%meson_install
%oreon_autosplit \
  opt:x11:%{_libdir}/libxkbcommon-x11.so.0* \
  opt:x11-devel:%{_libdir}/libxkbcommon-x11.so \
  opt:x11-devel:%{_includedir}/xkbcommon/xkbcommon-x11.h \
  opt:x11-devel:%{_libdir}/pkgconfig/xkbcommon-x11.pc \
  opt:utils:%{_bindir}/xkbcli \
  opt:utils:%{_libexecdir}/xkbcommon/xkbcli-compile-compose \
  opt:utils:%{_libexecdir}/xkbcommon/xkbcli-compile-keymap \
  opt:utils:%{_libexecdir}/xkbcommon/xkbcli-dump-keymap \
  opt:utils:%{_libexecdir}/xkbcommon/xkbcli-how-to-type \
  opt:utils:%{_libexecdir}/xkbcommon/xkbcli-interactive \
  opt:utils:%{_libexecdir}/xkbcommon/xkbcli-interactive-evdev \
  opt:utils:%{_libexecdir}/xkbcommon/xkbcli-list \
  opt:utils:%{_mandir}/man1/xkbcli-compile-compose.1* \
  opt:utils:%{_mandir}/man1/xkbcli-compile-keymap.1* \
  opt:utils:%{_mandir}/man1/xkbcli-how-to-type.1* \
  opt:utils:%{_mandir}/man1/xkbcli-interactive-evdev.1* \
  opt:utils:%{_mandir}/man1/xkbcli-list.1* \
  opt:utils:%{_mandir}/man1/xkbcli.1* \
  opt:utils:%{_datadir}/bash-completion/completions/xkbcli \
  opt:x11-utils:%{_libexecdir}/xkbcommon/xkbcli-interactive-x11 \
  opt:x11-utils:%{_libexecdir}/xkbcommon/xkbcli-dump-keymap-x11 \
  opt:x11-utils:%{_mandir}/man1/xkbcli-interactive-x11.1* \
  opt:x11-utils:%{_mandir}/man1/xkbcli-dump-keymap-x11.1*

%check
%meson_test

%ldconfig_scriptlets

%oreon_files
%license LICENSE

%oreon_files devel

%ldconfig_scriptlets x11

%oreon_files x11

%oreon_files x11-devel

%oreon_files utils

%oreon_files x11-utils

%changelog
%autochangelog
