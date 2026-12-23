# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash e7cab503d1d7d5849b89d2cf0e1ee60d0ef6d012407791b644b9cfc0cc225fdf
%global plugindir %{_libdir}/vlc/plugins
%global __provides_exclude_from ^%{plugindir}/.*$

Name:           vlc
Version:        3.0.24
Release:        1%{?dist}
Summary:        VLC media player
License:        GPL-2.0-or-later AND LGPL-2.1-or-later AND BSD-2-Clause AND BSD-3-Clause
URL:            https://www.videolan.org/vlc/
Source0:        https://download.videolan.org/pub/videolan/vlc/%{version}/vlc-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  bison
BuildRequires:  clang
BuildRequires:  desktop-file-utils
BuildRequires:  faad2-devel
BuildRequires:  flex
BuildRequires:  gcc-c++
BuildRequires:  gettext-devel
BuildRequires:  kernel-headers
BuildRequires:  libgcrypt-devel
BuildRequires:  libjpeg-turbo-devel
BuildRequires:  libmad-devel
BuildRequires:  libpng-devel
BuildRequires:  libtool
BuildRequires:  lua5.1
BuildRequires:  make
BuildRequires:  pkgconf-pkg-config
BuildRequires:  qt5-qtbase-private-devel
BuildRequires:  zlib-devel
BuildRequires:  pkgconfig(Qt5Core)
BuildRequires:  pkgconfig(Qt5Gui)
BuildRequires:  pkgconfig(Qt5Svg)
BuildRequires:  pkgconfig(Qt5Widgets)
BuildRequires:  pkgconfig(Qt5X11Extras)
BuildRequires:  pkgconfig(alsa)
BuildRequires:  pkgconfig(aom)
BuildRequires:  pkgconfig(avahi-client)
BuildRequires:  pkgconfig(dav1d)
BuildRequires:  pkgconfig(dbus-1)
BuildRequires:  pkgconfig(dvdnav)
BuildRequires:  pkgconfig(dvdread)
BuildRequires:  pkgconfig(egl)
BuildRequires:  pkgconfig(flac)
BuildRequires:  pkgconfig(fontconfig)
BuildRequires:  pkgconfig(freetype2)
BuildRequires:  pkgconfig(fribidi)
BuildRequires:  pkgconfig(gl)
BuildRequires:  pkgconfig(glesv2)
BuildRequires:  pkgconfig(gnutls)
BuildRequires:  pkgconfig(gstreamer-app-1.0)
BuildRequires:  pkgconfig(gstreamer-video-1.0)
BuildRequires:  pkgconfig(harfbuzz)
BuildRequires:  pkgconfig(libarchive)
BuildRequires:  pkgconfig(libass)
BuildRequires:  pkgconfig(libavcodec)
BuildRequires:  pkgconfig(libavformat)
BuildRequires:  pkgconfig(libavutil)
BuildRequires:  pkgconfig(libbluray)
BuildRequires:  pkgconfig(libdca)
BuildRequires:  pkgconfig(libmpg123)
BuildRequires:  pkgconfig(libnotify)
BuildRequires:  pkgconfig(libpulse)
BuildRequires:  pkgconfig(librsvg-2.0)
BuildRequires:  pkgconfig(libsecret-1)
BuildRequires:  pkgconfig(libssh2)
BuildRequires:  pkgconfig(libswscale)
BuildRequires:  pkgconfig(libudev)
BuildRequires:  pkgconfig(libva)
BuildRequires:  pkgconfig(libva-drm)
BuildRequires:  pkgconfig(libva-wayland)
BuildRequires:  pkgconfig(libva-x11)
BuildRequires:  pkgconfig(libxml-2.0)
BuildRequires:  pkgconfig(lua5.1)
BuildRequires:  pkgconfig(ncursesw)
BuildRequires:  pkgconfig(ogg)
BuildRequires:  pkgconfig(opus)
BuildRequires:  pkgconfig(samplerate)
BuildRequires:  pkgconfig(smbclient)
BuildRequires:  pkgconfig(soxr)
BuildRequires:  pkgconfig(speex)
BuildRequires:  pkgconfig(speexdsp)
BuildRequires:  pkgconfig(taglib)
BuildRequires:  pkgconfig(theoradec)
BuildRequires:  pkgconfig(theoraenc)
BuildRequires:  pkgconfig(vorbis)
BuildRequires:  pkgconfig(vorbisenc)
BuildRequires:  pkgconfig(vpx)
BuildRequires:  pkgconfig(wayland-client)
BuildRequires:  pkgconfig(wayland-egl)
BuildRequires:  pkgconfig(wayland-protocols)
BuildRequires:  pkgconfig(wayland-scanner)
BuildRequires:  pkgconfig(x11)
BuildRequires:  pkgconfig(x264)
BuildRequires:  pkgconfig(xcb)
BuildRequires:  pkgconfig(xcb-composite)
BuildRequires:  pkgconfig(xcb-keysyms)
BuildRequires:  pkgconfig(xcb-randr)
BuildRequires:  pkgconfig(xcb-shm)
BuildRequires:  pkgconfig(xcb-xv)
BuildRequires:  pkgconfig(xext)
BuildRequires:  pkgconfig(xinerama)
BuildRequires:  pkgconfig(xpm)
BuildRequires:  pkgconfig(xproto)
Recommends:     gstreamer1-plugin-openh264

%description
VLC plays audio and video files, DVDs, audio CDs and network streams.
It includes a Qt interface, command-line tools and playback plugins.

%package devel
Summary:        Headers and development files for LibVLC and VLC plugins
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description devel
Headers and pkg-config files for applications embedding LibVLC and for
developing VLC plugins.

%prep
%oreon_sha256
%autosetup

%build
export BUILDCC=clang
export LUAC=%{_bindir}/luac5.1
%configure \
    --disable-static \
    --disable-rpath \
    --disable-optimizations \
    --disable-update-check \
    --disable-libplacebo \
    --disable-postproc \
    --enable-qt \
    --enable-dbus \
    --enable-lua \
    --enable-dca \
    --enable-xcb \
    --enable-wayland \
    --enable-alsa \
    --enable-pulse \
    --enable-avcodec \
    --enable-avformat \
    --enable-swscale \
    --enable-gst-decode \
    --enable-libass \
    --enable-gnutls \
    --with-kde-solid=%{_datadir}/solid/actions
%make_build

%install
%make_install
find %{buildroot}%{_libdir} -name '*.la' -delete
rm -f %{buildroot}%{plugindir}/plugins.dat %{buildroot}%{_libdir}/vlc/libcompat.a
%oreon_autosplit

%check
desktop-file-validate %{buildroot}%{_datadir}/applications/vlc.desktop
test -x %{buildroot}%{_bindir}/vlc
test -x %{buildroot}%{_libdir}/vlc/vlc-cache-gen
for plugin in gui/libqt codec/libavcodec demux/libavformat codec/libgstdecode audio_output/libpulse audio_output/libalsa; do
    test -f %{buildroot}%{plugindir}/${plugin}_plugin.so
done

%transfiletriggerin -- %{plugindir}
%{_libdir}/vlc/vlc-cache-gen %{plugindir}

%transfiletriggerpostun -- %{plugindir}
if [ -x %{_libdir}/vlc/vlc-cache-gen ]; then
    %{_libdir}/vlc/vlc-cache-gen %{plugindir}
fi

%oreon_files
%license COPYING COPYING.LIB
%ghost %{plugindir}/plugins.dat

%oreon_files devel

%changelog
%autochangelog
