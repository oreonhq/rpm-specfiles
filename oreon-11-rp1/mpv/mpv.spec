# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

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
%meson
%meson_build

%install
%meson_install

%check
%meson_test

%ldconfig_scriptlets libs

%files
%license LICENSE.GPL LICENSE.LGPL
%doc README.md RELEASE_NOTES
%{_bindir}/mpv
%{_datadir}/applications/mpv.desktop
%{_datadir}/icons/hicolor/*/apps/mpv.*
%{_datadir}/metainfo/io.mpv.Mpv.metainfo.xml
%{_datadir}/mpv/
%{_datadir}/zsh/site-functions/_mpv
%{_datadir}/bash-completion/completions/mpv
%{_datadir}/fish/vendor_completions.d/mpv.fish
%{_mandir}/man1/mpv.1*

%files libs
%{_libdir}/libmpv.so.2*

%files devel
%{_includedir}/mpv/
%{_libdir}/libmpv.so
%{_libdir}/pkgconfig/mpv.pc

%changelog
%autochangelog
