# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 3e76b6840a74ad2392cf03bfa16ca21209ed555e1c50c7bc193821c9c209053b
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

%global udevdir %(pkg-config --variable=udevdir udev)

Name:           libinput
Version:        1.33.1
Release:        1%{?dist}
Summary:        Input device library

License:        MIT
URL:            http://www.freedesktop.org/wiki/Software/libinput/
%if 0%{?gitdate}
Source0:        %{name}-%{gitdate}.tar.xz
Source1:        make-git-snapshot.sh
Source2:        commitid
%else
Source0:        https://gitlab.freedesktop.org/libinput/libinput/-/archive/%{version}/libinput-%{version}.tar.bz2
%endif

BuildRequires: oreon-rpm-macros
BuildRequires: clang
BuildRequires: gcc
BuildRequires:  git-core
BuildRequires:  meson
BuildRequires:  pkgconfig(libudev)
BuildRequires:  pkgconfig(mtdev) >= 1.1.0
BuildRequires:  pkgconfig(libevdev) >= 0.4
BuildRequires:  pkgconfig(libwacom) >= 0.20
BuildRequires:  pkgconfig(udev)
BuildRequires:  python3-rpm-macros

BuildRequires:  lua-devel

%description
libinput is a library that handles input devices for display servers and other
applications that need to directly deal with input devices.

It provides device detection, device handling, input device event processing
and abstraction so minimize the amount of custom input code the user of
libinput need to provide the common set of functionality that users expect.

%package        devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    devel
The %{name}-devel package contains libraries and header files for
developing applications that use %{name}.

%package        utils
Summary:        Utilities and tools for debugging %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       python3-pyudev python3-libevdev

%description    utils
The %{name}-utils package contains tools to debug hardware and analyze
%{name}.

%package        test
Summary:        libinput integration test suite
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    test
The %{name}-test package contains the libinput test suite. It is not
intended to be run by users.

%prep
%oreon_sha256
%autosetup -S git -p1
%py3_shebang_fix $(git grep -l  '#!/usr/bin/.*python3')

%build
%meson -Ddebug-gui=false \
       -Ddocumentation=false \
       -Dtests=true \
       -Dinstall-tests=true \
       -Dautoload-plugins=true \
       -Dudev-dir=%{udevdir}
%meson_build

%install
%meson_install
%oreon_autosplit \
  opt:utils:%{_libexecdir}/libinput/libinput-analyze \
  opt:utils:%{_libexecdir}/libinput/libinput-analyze-buttons \
  opt:utils:%{_libexecdir}/libinput/libinput-analyze-per-slot-delta \
  opt:utils:%{_libexecdir}/libinput/libinput-analyze-recording \
  opt:utils:%{_libexecdir}/libinput/libinput-analyze-touch-down-state \
  opt:utils:%{_libexecdir}/libinput/libinput-debug-tablet \
  opt:utils:%{_libexecdir}/libinput/libinput-debug-tablet-pad \
  opt:utils:%{_libexecdir}/libinput/libinput-list-kernel-devices \
  opt:utils:%{_libexecdir}/libinput/libinput-measure \
  opt:utils:%{_libexecdir}/libinput/libinput-measure-fuzz \
  opt:utils:%{_libexecdir}/libinput/libinput-measure-touchpad-tap \
  opt:utils:%{_libexecdir}/libinput/libinput-measure-touchpad-pressure \
  opt:utils:%{_libexecdir}/libinput/libinput-measure-touchpad-size \
  opt:utils:%{_libexecdir}/libinput/libinput-measure-touch-size \
  opt:utils:%{_libexecdir}/libinput/libinput-quirks \
  opt:utils:%{_libexecdir}/libinput/libinput-record \
  opt:utils:%{_libexecdir}/libinput/libinput-replay \
  opt:utils:%{_mandir}/man1/libinput-analyze.1* \
  opt:utils:%{_mandir}/man1/libinput-analyze-buttons.1* \
  opt:utils:%{_mandir}/man1/libinput-analyze-per-slot-delta.1* \
  opt:utils:%{_mandir}/man1/libinput-analyze-recording.1* \
  opt:utils:%{_mandir}/man1/libinput-analyze-touch-down-state.1* \
  opt:utils:%{_mandir}/man1/libinput-debug-tablet.1* \
  opt:utils:%{_mandir}/man1/libinput-debug-tablet-pad.1* \
  opt:utils:%{_mandir}/man1/libinput-list-kernel-devices.1* \
  opt:utils:%{_mandir}/man1/libinput-measure.1* \
  opt:utils:%{_mandir}/man1/libinput-measure-fuzz.1* \
  opt:utils:%{_mandir}/man1/libinput-measure-touchpad-tap.1* \
  opt:utils:%{_mandir}/man1/libinput-measure-touch-size.1* \
  opt:utils:%{_mandir}/man1/libinput-measure-touchpad-pressure.1* \
  opt:utils:%{_mandir}/man1/libinput-measure-touchpad-size.1* \
  opt:utils:%{_mandir}/man1/libinput-quirks.1* \
  opt:utils:%{_mandir}/man1/libinput-quirks-list.1* \
  opt:utils:%{_mandir}/man1/libinput-quirks-validate.1* \
  opt:utils:%{_mandir}/man1/libinput-record.1* \
  opt:utils:%{_mandir}/man1/libinput-replay.1* \
  opt:test:%{_libexecdir}/libinput/libinput-test \
  opt:test:%{_libexecdir}/libinput/libinput-test-suite \
  opt:test:%{_libexecdir}/libinput/libinput-test-utils \
  opt:test:%{_mandir}/man1/libinput-test.1* \
  opt:test:%{_mandir}/man1/libinput-test-suite.1*

%post
%{?ldconfig}

%ldconfig_postun

%oreon_files
%doc COPYING

%oreon_files devel

%oreon_files utils

%oreon_files test

%changelog
%autochangelog
