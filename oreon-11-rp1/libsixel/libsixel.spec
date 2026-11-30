# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash b6654928bd423f92e6da39eb1f40f10000ae2cc6247247fc1882dcff6acbdfc8

Name: libsixel
Version: 1.10.5
Release: 1%{?dist}
Summary: Encoder and decoder for DEC SIXEL graphics
License: MIT
URL: https://github.com/libsixel/libsixel
Source0: https://github.com/libsixel/libsixel/archive/refs/tags/v%{version}.tar.gz

BuildRequires: oreon-rpm-macros
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: gcc
BuildRequires: pkgconfig
BuildRequires: pkgconfig(libjpeg)
BuildRequires: pkgconfig(libpng)
BuildRequires: pkgconfig(gdk-pixbuf-2.0)
BuildRequires: pkgconfig(libcurl)
BuildRequires: pkgconfig(gdlib)

%description
libsixel encodes and decodes SIXEL terminal graphics.

%package devel
Summary: Development files for %{name}
Requires: %{name}%{?_isa} = %{version}-%{release}
%description devel
%{summary}.

%prep
%oreon_sha256
%autosetup -n libsixel-%{version} -p1

%build
%meson \
  -Dtests=enabled \
  -Dgdk-pixbuf2=enabled \
  -Dlibcurl=enabled \
  -Djpeg=enabled \
  -Dpng=enabled \
  -Dgd=enabled
%meson_build

%install
%meson_install

%check
%meson_test

%ldconfig_scriptlets

%files
%license LICENSE
%doc README.md
%{_bindir}/img2sixel
%{_bindir}/sixel2png
%{_libdir}/libsixel.so.1*
%{_mandir}/man1/img2sixel.1*
%{_mandir}/man1/sixel2png.1*
%{_datadir}/bash-completion/completions/img2sixel
%{_datadir}/zsh/site-functions/_img2sixel

%files devel
%{_includedir}/sixel.h
%{_libdir}/libsixel.so
%{_libdir}/pkgconfig/libsixel.pc
%{_mandir}/man3/sixel.3*

%changelog
%autochangelog
