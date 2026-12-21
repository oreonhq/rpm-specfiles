# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 190007b45a08cccc9a46cd1f792e7e67680a2c545398a3a9a3e99b142e64ba94
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: freerdp
Version: 3.34.2
Release: 1%{?dist}
Summary: Free implementation of the Remote Desktop Protocol (RDP)
License: Apache-2.0 AND HPND AND LGPL-2.1-or-later AND OFL-1.1
URL: https://www.freerdp.com/
Source0: https://github.com/FreeRDP/FreeRDP/releases/download/%{version}/freerdp-%{version}.tar.gz

Provides: xfreerdp = %{version}-%{release}
Requires: %{name}-libs%{?_isa} = %{version}-%{release}
Requires: libwinpr%{?_isa} = %{version}-%{release}
Requires: python3
Requires: xdg-utils
Requires: desktop-file-utils

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: cmake
BuildRequires: ninja-build
BuildRequires: gcc-c++
BuildRequires: alsa-lib-devel
BuildRequires: cups-devel
BuildRequires: gsm-devel
BuildRequires: lame-devel
BuildRequires: libicu-devel
BuildRequires: libjpeg-turbo-devel
BuildRequires: libX11-devel
BuildRequires: libXcursor-devel
BuildRequires: libXdamage-devel
BuildRequires: libXext-devel
BuildRequires: libXi-devel
BuildRequires: libXinerama-devel
BuildRequires: libxkbfile-devel
BuildRequires: libXrandr-devel
BuildRequires: libXtst-devel
BuildRequires: libXv-devel
BuildRequires: pam-devel
BuildRequires: python3-devel
BuildRequires: zlib-devel
BuildRequires: json-c-devel
BuildRequires: pkgconfig(cairo)
BuildRequires: pkgconfig(krb5)
BuildRequires: pkgconfig(fdk-aac)
BuildRequires: pkgconfig(fuse3)
BuildRequires: cmake(SDL3)
BuildRequires: cmake(SDL3_image)
BuildRequires: cmake(SDL3_ttf)
BuildRequires: uriparser-devel
BuildRequires: pkgconfig(sso-mib)
BuildRequires: pkgconfig(libcbor)
BuildRequires: pkgconfig(libfido2)
BuildRequires: pkgconfig(libpcsclite)
BuildRequires: pkgconfig(libpulse)
BuildRequires: pkgconfig(libsystemd)
BuildRequires: pkgconfig(libusb-1.0)
BuildRequires: pkgconfig(libwebp)
BuildRequires: pkgconfig(openssl)
BuildRequires: pkgconfig(opus)
BuildRequires: pkgconfig(soxr)
BuildRequires: pkgconfig(aom)
BuildRequires: pkgconfig(openh264)
BuildRequires: pkgconfig(wayland-client)
BuildRequires: pkgconfig(wayland-scanner)
BuildRequires: pkgconfig(xkbcommon)
BuildRequires: docbook-style-xsl
BuildRequires: libxslt
%endif

%description
The xfreerdp and wlfreerdp Remote Desktop Protocol (RDP) clients from the
FreeRDP project.

xfreerdp and wlfreerdp can connect to RDP servers such as Microsoft Windows
machines, xrdp and VirtualBox.

%package libs
Summary: Core libraries implementing the RDP protocol
Requires: libwinpr%{?_isa} = %{version}-%{release}
Provides: %{name}-plugins = %{version}-%{release}

%description libs
libfreerdp-core can be embedded in applications.

libfreerdp-channels and libfreerdp-kbd might be convenient to use in X
applications together with libfreerdp-core.

libfreerdp-core can be extended with plugins handling RDP channels.

%package devel
Summary: Development files for %{name}
Requires: %{name}-libs%{?_isa} = %{version}-%{release}
Requires: pkgconfig
Requires: cmake

%description devel
The %{name}-devel package contains libraries and header files for developing
applications that use %{name}-libs.

%package server
Summary: Server support for %{name}
Requires: libwinpr%{?_isa} = %{version}-%{release}
Requires: %{name}-libs%{?_isa} = %{version}-%{release}

%description server
The %{name}-server package contains servers which can export a desktop via
the RDP protocol.

%package -n libwinpr
Summary: Windows Portable Runtime
Provides: %{name}-libwinpr = %{version}-%{release}

%description -n libwinpr
WinPR provides API compatibility for applications targeting non-Windows
environments. When on Windows, the original native API is being used instead of
the equivalent WinPR implementation, without having to modify the code using it.

%package -n libwinpr-devel
Summary: Windows Portable Runtime development files
Requires: libwinpr%{?_isa} = %{version}-%{release}
Requires: pkgconfig
Requires: cmake

%description -n libwinpr-devel
The %{name}-libwinpr-devel package contains libraries and header files for
developing applications that use %{name}-libwinpr.

%prep
%oreon_sha256
%autosetup -p1
%py3_shebang_fix client/common/xdg-aad-helper/xdg-aad-helper.py client/common/xdg-aad-helper/freerdp_aad_handler.py

%build
%oreon_cmake \
  -DCMAKE_SKIP_INSTALL_RPATH=ON \
  -DCMAKE_INSTALL_LIBDIR:PATH=%{_lib} \
  -DBUILD_TESTING=OFF \
  -DCHANNEL_RDP2TCP=ON \
  -DCHANNEL_RDP2TCP_CLIENT=ON \
  -DCHANNEL_RDPEWA=ON \
  -DCHANNEL_RDPEWA_CLIENT=ON \
  -DWITH_ALSA=ON \
  -DWITH_AAD=ON \
  -DWITH_CAIRO=ON \
  -DWITH_CUPS=ON \
  -DWITH_CHANNELS=ON \
  -DWITH_CLIENT=ON \
  -DWITH_CLIENT_SDL=ON \
  -DWITH_SDL_IMAGE_DIALOGS=ON \
  -DWITH_FDK_AAC=ON \
  -DWITH_FFMPEG=OFF \
  -DWITH_FUSE=ON \
  -DWITH_GFX_AV1=ON \
  -DWITH_JPEG=ON \
  -DWITH_JSONC_REQUIRED=ON \
  -DWITH_KEYBOARD_LAYOUT_FROM_FILE=ON \
  -DWITH_KRB5=ON \
  -DWITH_MANPAGES=ON \
  -DWITH_OPENCL=OFF \
  -DWITH_OPENH264=ON \
  -DWITH_OPENSSL=ON \
  -DWITH_OPUS=ON \
  -DWITH_PCSC=ON \
  -DWITH_PKCS11=ON \
  -DWITH_PULSE=ON \
  -DWITH_RDTK=ON \
  -DWITH_SAMPLE=OFF \
  -DWITH_SERVER=ON \
  -DWITH_SERVER_INTERFACE=ON \
  -DWITH_SHADOW_X11=ON \
  -DWITH_SHADOW_MAC=ON \
  -DWITH_SOXR=ON \
  -DWITH_SSO_MIB=ON \
  -DWITH_SWSCALE=OFF \
  -DWITH_TIMEZONE_COMPILED=OFF \
  -DWITH_TIMEZONE_FROM_FILE=ON \
  -DWITH_URIPARSER=ON \
  -DWITH_VERBOSE_WINPR_ASSERT=OFF \
  -DWITH_VIDEO_FFMPEG=OFF \
  -DWITH_WAYLAND=ON \
  -DWITH_X11=ON \
  -DWITH_XCURSOR=ON \
  -DWITH_XDG_AAD_AUTH_HELPER=ON \
  -DWITH_XEXT=ON \
  -DWITH_XKBFILE=ON \
  -DWITH_XI=ON \
  -DWITH_XINERAMA=ON \
  -DWITH_XRENDER=ON \
  -DWITH_XTEST=ON \
  -DWITH_XV=ON \
  -DWITH_SSE2=ON \
  -DUWAC_FORCE_STATIC_BUILD=ON \
  -DWINPR_UTILS_IMAGE_PNG=ON \
  -DWINPR_UTILS_IMAGE_WEBP=ON \
  -DWINPR_UTILS_IMAGE_JPEG=ON
%oreon_cmake_build

%install
%oreon_cmake_install
find %{buildroot} -name "*.a" -delete

%files
%{_bindir}/winpr-hash
%{_bindir}/sdl-freerdp
%{_bindir}/winpr-makecert
%{_bindir}/wlfreerdp
%{_bindir}/xfreerdp
%{_libexecdir}/freerdp-aad-handler
%{_libexecdir}/freerdp-xdg-aad-helper
%{_mandir}/man1/winpr-hash.1*
%{_mandir}/man1/sdl-freerdp.1*
%{_mandir}/man1/winpr-makecert.1*
%{_mandir}/man1/wlfreerdp.1*
%{_mandir}/man1/xfreerdp.1*

%files libs
%license LICENSE
%doc README.md ChangeLog
%{_datadir}/FreeRDP/
%{_libdir}/freerdp3/
%{_libdir}/libfreerdp-client3.so.*
%{_libdir}/libfreerdp-server3.so.*
%{_libdir}/libfreerdp-server-proxy3.so.*
%{_libdir}/libfreerdp-shadow3.so.*
%{_libdir}/libfreerdp-shadow-subsystem3.so.*
%{_libdir}/libfreerdp3.so.*
%{_libdir}/librdtk0.so.*
%{_mandir}/man7/freerdp.*
%{_mandir}/man7/wlog.*

%files devel
%{_includedir}/freerdp3/
%{_includedir}/rdtk0/
%{_libdir}/cmake/FreeRDP3/
%{_libdir}/cmake/FreeRDP-Client3/
%{_libdir}/cmake/FreeRDP-Proxy3/
%{_libdir}/cmake/FreeRDP-Server3/
%{_libdir}/cmake/FreeRDP-Shadow3/
%{_libdir}/cmake/rdtk0/
%{_libdir}/libfreerdp-client3.so
%{_libdir}/libfreerdp-server3.so
%{_libdir}/libfreerdp-server-proxy3.so
%{_libdir}/libfreerdp-shadow3.so
%{_libdir}/libfreerdp-shadow-subsystem3.so
%{_libdir}/libfreerdp3.so
%{_libdir}/librdtk0.so
%{_libdir}/pkgconfig/freerdp3.pc
%{_libdir}/pkgconfig/freerdp-client3.pc
%{_libdir}/pkgconfig/freerdp-server3.pc
%{_libdir}/pkgconfig/freerdp-server-proxy3.pc
%{_libdir}/pkgconfig/freerdp-shadow3.pc
%{_libdir}/pkgconfig/rdtk0.pc

%files server
%{_bindir}/freerdp-proxy
%{_bindir}/freerdp-shadow-cli
%{_mandir}/man1/freerdp-proxy.1*
%{_mandir}/man1/freerdp-shadow-cli.1*

%files -n libwinpr
%license LICENSE
%doc README.md ChangeLog
%{_datadir}/WinPR/
%{_libdir}/libwinpr3.so.*
%{_libdir}/libwinpr-tools3.so.*

%files -n libwinpr-devel
%{_libdir}/cmake/WinPR3/
%{_libdir}/cmake/WinPR-tools3/
%{_includedir}/winpr3/
%{_libdir}/libwinpr3.so
%{_libdir}/libwinpr-tools3.so
%{_libdir}/pkgconfig/winpr3.pc
%{_libdir}/pkgconfig/winpr-tools3.pc
