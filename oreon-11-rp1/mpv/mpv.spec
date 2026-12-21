# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global __meson_auto_features auto

%global source0_hash bcfebbfa2b65a6d88dc97ea18117831072373e38b5785a2afb874ed4df5070dd

Name: mpv
Version: 0.42.0
Release: 1%{?dist}
Summary: Video player based on MPlayer and mplayer2
License: GPL-2.0-or-later
URL: https://mpv.io
Source0: https://github.com/mpv-player/mpv/archive/refs/tags/v%{version}.tar.gz

BuildRequires: oreon-rpm-macros
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: gcc
BuildRequires: python3
BuildRequires: python3-docutils
BuildRequires: pkgconfig
BuildRequires: pkgconfig(alsa)
BuildRequires: pkgconfig(libpulse)
BuildRequires: pkgconfig(openal)
BuildRequires: pkgconfig(sdl2)
BuildRequires: pkgconfig(jack)
BuildRequires: pkgconfig(libpipewire-0.3)
BuildRequires: pkgconfig(lua5.1)
BuildRequires: pkgconfig(libplacebo)
BuildRequires: pkgconfig(libavdevice)
BuildRequires: pkgconfig(libavcodec)
BuildRequires: pkgconfig(libavfilter)
BuildRequires: pkgconfig(libavformat)
BuildRequires: pkgconfig(libavutil)
BuildRequires: pkgconfig(libswresample)
BuildRequires: pkgconfig(libswscale)
BuildRequires: pkgconfig(libass)
BuildRequires: pkgconfig(lcms2)
BuildRequires: pkgconfig(libarchive)
BuildRequires: pkgconfig(libbluray)
BuildRequires: pkgconfig(dvdnav)
BuildRequires: pkgconfig(dvdread)
BuildRequires: pkgconfig(libcdio)
BuildRequires: pkgconfig(libcdio_paranoia)
BuildRequires: pkgconfig(caca)
BuildRequires: pkgconfig(libsixel)
BuildRequires: pkgconfig(libdisplay-info)
BuildRequires: pkgconfig(libva)
BuildRequires: pkgconfig(vdpau)
BuildRequires: pkgconfig(vulkan)
BuildRequires: pkgconfig(libzimg)
BuildRequires: pkgconfig(rubberband)
BuildRequires: pkgconfig(uchardet)
BuildRequires: pkgconfig(vapoursynth)
BuildRequires: pkgconfig(harfbuzz)
BuildRequires: pkgconfig(libjpeg)
BuildRequires: pkgconfig(wayland-client)
BuildRequires: pkgconfig(wayland-cursor)
BuildRequires: pkgconfig(wayland-protocols)
BuildRequires: pkgconfig(xkbcommon)
BuildRequires: pkgconfig(egl)
BuildRequires: pkgconfig(gl)
BuildRequires: pkgconfig(x11)
BuildRequires: pkgconfig(xext)
BuildRequires: pkgconfig(xinerama)
BuildRequires: pkgconfig(xpresent)
BuildRequires: pkgconfig(xrandr)
BuildRequires: pkgconfig(xscrnsaver)
BuildRequires: pkgconfig(libdrm)
BuildRequires: pkgconfig(gbm)
BuildRequires: vulkan-headers
BuildRequires: pkgconfig(wayland-scanner)

%description
mpv is a media player for the command line and a library for embedding
playback in other applications.

%package devel
Summary: Development files for %{name}
Requires: %{name}%{?_isa} = %{version}-%{release}
%description devel
%{summary}.

%package libs
Summary: Library for %{name}
%description libs
%{summary}.

%prep
%oreon_sha256
%autosetup -n mpv-%{version} -p1

%build
%meson \
  -Dlibmpv=true \
  -Dbuild-date=false \
  -Dtests=true \
  -Dcaca=enabled \
  -Dcdda=enabled \
  -Dcplugins=enabled \
  -Ddrm=enabled \
  -Degl=enabled \
  -Ddvbin=enabled \
  -Ddvdnav=enabled \
  -Dgl=enabled \
  -Djack=enabled \
  -Dlcms2=enabled \
  -Dlibarchive=enabled \
  -Dlibbluray=enabled \
  -Dmanpage-build=enabled \
  -Dpipewire=enabled \
  -Drubberband=enabled \
  -Dsixel=enabled \
  -Duchardet=enabled \
  -Dvapoursynth=enabled \
  -Dvaapi=enabled \
  -Dvdpau=enabled \
  -Dvulkan=enabled \
  -Dwayland=enabled \
  -Dx11=enabled \
  -Dzimg=enabled \
  -Dzlib=enabled \
  -Djavascript=disabled \
  -Dopensles=disabled
%meson_build

%install
%meson_install
%oreon_autosplit 'libs:%{_libdir}/libmpv.so.*'

%check
%meson_test

%ldconfig_scriptlets libs

%oreon_files
%license LICENSE.GPL LICENSE.LGPL
%doc README.md RELEASE_NOTES

%oreon_files libs

%oreon_files devel

%changelog
%autochangelog
