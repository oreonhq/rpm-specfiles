# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 73dd5d5c7e67993d33de0930df5189bd5cb8883d8e3c81ab7866b1370f029eb3
%global source1_hash 49d3bbef87c2cf21e49479e044dd7cd4fc7457d551266914e86d9a45c2b3d984
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

%global majorversion 1
%global minorversion 6
%global microversion 12

%global apiversion   0.3
%global spaversion   0.2
%global soversion    0
%global libversion   %{soversion}.%(bash -c '((intversion = (%{minorversion} * 100) + %{microversion})); echo ${intversion}').0
%global ms_version   0.4.2

%global baserelease 3

%global _hardened_build 1

%global multilib_archs x86_64 %{ix86} ppc64 ppc s390x s390 sparc64 sparcv9 ppc64le

%bcond_without alsa
%bcond_without vulkan
%bcond pulse 1
%bcond jack 1
%if 0%{?with_bootstrap}
%bcond gstreamer 0
%bcond jackserver_plugin 0
%bcond libmysofa 0
%bcond lv2 0
%else
%bcond gstreamer 1
%bcond jackserver_plugin 1
%bcond libmysofa 1
%bcond lv2 1
%endif
%bcond_with roc
%bcond_with ffado
%bcond_with onnx

%if ("%{_arch}" == "s390x") || ("%{_arch}" == "ppc64le")
%bcond_with libcamera_plugin
%else
%if 0%{?with_bootstrap}
%bcond libcamera_plugin 0
%else
%bcond libcamera_plugin 1
%endif
%endif

%bcond_without v4l2


Name:           pipewire
Summary:        Media Sharing Server
Version:        %{majorversion}.%{minorversion}.%{microversion}
Release:        1%{?dist}
License:        MIT
URL:            https://pipewire.org/
%if 0%{?snapdate}
Source0:        https://gitlab.freedesktop.org/pipewire/pipewire/-/archive/%{gitcommit}/pipewire-%{shortcommit}.tar.gz
%else
Source0:        https://gitlab.freedesktop.org/pipewire/pipewire/-/archive/%{version}/pipewire-%{version}.tar.bz2
%endif
Source1:        pipewire.sysusers

BuildRequires: oreon-rpm-macros
BuildRequires: clang
BuildRequires: gcc
BuildRequires:  gettext
BuildRequires:  meson >= 0.59.0
BuildRequires:  gcc-c++
BuildRequires:  pkgconfig
BuildRequires:  pkgconfig(libudev)
BuildRequires:  pkgconfig(x11-xcb)
BuildRequires:  pkgconfig(xfixes)
BuildRequires:  pkgconfig(dbus-1)
BuildRequires:  pkgconfig(glib-2.0) >= 2.32
BuildRequires:  pkgconfig(gio-unix-2.0) >= 2.32
%if %{with gstreamer}
BuildRequires:  pkgconfig(gstreamer-1.0) >= 1.10.0
BuildRequires:  pkgconfig(gstreamer-base-1.0) >= 1.10.0
BuildRequires:  pkgconfig(gstreamer-plugins-base-1.0) >= 1.10.0
BuildRequires:  pkgconfig(gstreamer-net-1.0) >= 1.10.0
BuildRequires:  pkgconfig(gstreamer-allocators-1.0) >= 1.10.0
%endif
%ifnarch s390x
BuildRequires:  pkgconfig(ldacBT-enc)
BuildRequires:  pkgconfig(ldacBT-abr)
%endif
BuildRequires:  pkgconfig(fdk-aac)
BuildRequires:  pkgconfig(bluez)
BuildRequires:  systemd
BuildRequires:  systemd-devel
BuildRequires:  alsa-lib-devel
BuildRequires:  libv4l-devel
BuildRequires:  doxygen
BuildRequires:  python3-docutils
BuildRequires:  graphviz
BuildRequires:  sbc-devel
BuildRequires:  liblc3-devel
BuildRequires:  libsndfile-devel
BuildRequires:  ncurses-devel
BuildRequires:  pulseaudio-libs-devel
BuildRequires:  avahi-devel
BuildRequires:  pkgconfig(webrtc-audio-processing-2)
BuildRequires:  libusb1-devel
BuildRequires:  readline-devel
BuildRequires:  openssl-devel
BuildRequires:  libcanberra-devel
BuildRequires:  libuv-devel
BuildRequires:  speexdsp-devel
BuildRequires:  pkgconfig(opus)
BuildRequires:  systemd-rpm-macros
BuildRequires:  libebur128-devel
BuildRequires:  fftw-devel
BuildRequires:  spandsp-devel

Requires:       %{name}-libs%{?_isa} = %{version}-%{release}
Requires:       systemd
Requires:       rtkit
Requires:       pipewire-session-manager
Suggests:       wireplumber
Recommends:     pipewire-plugin-libcamera

%description
PipeWire is a multimedia server for Linux and other Unix like operating
systems.

%package libs
Summary:        Libraries for PipeWire clients
License:        MIT AND GPL-2.0-or-later AND BSD-2-Clause AND LGPL-2.0-or-later
Recommends:     %{name}%{?_isa} = %{version}-%{release}
Obsoletes:      %{name}-libpulse < %{version}-%{release}

%description libs
This package contains the runtime libraries for any application that wishes
to interface with a PipeWire media server.

%if %{with gstreamer}
%package gstreamer
Summary:        GStreamer elements for PipeWire
License:        MIT
Recommends:     %{name}%{?_isa} = %{version}-%{release}
Requires:       %{name}-libs%{?_isa} = %{version}-%{release}

%description gstreamer
This package contains GStreamer elements to interface with a
PipeWire media server.
%endif

%package devel
Summary:        Headers and libraries for PipeWire client development
License:        MIT
Requires:       %{name}-libs%{?_isa} = %{version}-%{release}
%description devel
Headers and libraries for developing applications that can communicate with
a PipeWire media server.

%package doc
Summary:        PipeWire media server documentation
License:        MIT

%description doc
This package contains documentation for the PipeWire media server.

%package utils
Summary:        PipeWire media server utilities
License:        MIT
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       %{name}-libs%{?_isa} = %{version}-%{release}

%description utils
This package contains command line utilities for the PipeWire media server.

%if %{with alsa}
%package alsa
Summary:        PipeWire media server ALSA support
License:        MIT
Recommends:     %{name}%{?_isa} = %{version}-%{release}
Requires:       %{name}-libs%{?_isa} = %{version}-%{release}
Supplements:    %{name} = %{version}-%{release}
Obsoletes:      alsa-plugins-jack < 1.2.2-5
Obsoletes:      alsa-plugins-pulseaudio < 1.2.2-5

%description alsa
This package contains an ALSA plugin for the PipeWire media server.
%endif

%if %{with jack}
%package jack-audio-connection-kit-libs
Summary:        PipeWire JACK implementation libraries
License:        MIT
Recommends:     %{name}%{?_isa} = %{version}-%{release}
Requires:       %{name}-libs%{?_isa} = %{version}-%{release}
Requires:       %{name}-jack-audio-connection-kit%{?_isa} = %{version}-%{release}
Conflicts:      %{name}-libjack < 0.3.13-6
Conflicts:      %{name}-jack-audio-connection-kit < 0.3.13-6
Obsoletes:      %{name}-libjack < 0.3.19-2
Provides:       %{name}-libjack = %{version}-%{release}
Provides:       %{name}-libjack%{?_isa} = %{version}-%{release}

%description jack-audio-connection-kit-libs
This package provides a JACK implementation libraries based on PipeWire

%package jack-audio-connection-kit
Summary:        PipeWire JACK implementation
License:        MIT
Recommends:     %{name}%{?_isa} = %{version}-%{release}
Requires:       %{name}-jack-audio-connection-kit-libs%{?_isa} = %{version}-%{release}
Supplements:    %{name} = %{version}-%{release}
Obsoletes:      jack-audio-connection-kit < 1.9.16-2
Obsoletes:      jack-audio-connection-kit-example-clients < 1.9.22

%description jack-audio-connection-kit
This package provides a JACK implementation based on PipeWire

%package jack-audio-connection-kit-devel
Summary:        Development files for %{name}-jack-audio-connection-kit
License:        MIT
Requires:       %{name}-jack-audio-connection-kit-libs%{?_isa} = %{version}-%{release}
Conflicts:      jack-audio-connection-kit-devel
Enhances:       %{name}-jack-audio-connection-kit-libs

%description jack-audio-connection-kit-devel
This package provides development files for building JACK applications
using PipeWire's JACK library.
%endif

%if %{with jackserver_plugin}
%package plugin-jack
Summary:        PipeWire media server JACK support
License:        MIT
BuildRequires:  jack-audio-connection-kit-devel
Recommends:     %{name}%{?_isa} = %{version}-%{release}
Requires:       %{name}-jack-audio-connection-kit-libs = %{version}-%{release}
Requires:       %{name}-libs%{?_isa} = %{version}-%{release}
Requires:       jack-audio-connection-kit

%description plugin-jack
This package contains the PipeWire spa plugin to connect to a JACK server.
%endif

%if %{with libcamera_plugin}
%package plugin-libcamera
Summary:        PipeWire media server libcamera support
License:        MIT
BuildRequires:  libcamera-devel
BuildRequires:  libdrm-devel
Recommends:     %{name}%{?_isa} = %{version}-%{release}
Requires:       %{name}-libs%{?_isa} = %{version}-%{release}
Requires:       libcamera
Requires:       libdrm

%description plugin-libcamera
This package contains the PipeWire spa plugin to access cameras through libcamera.
%endif

%if %{with vulkan}
%package plugin-vulkan
Summary:        PipeWire media server vulkan support
License:        MIT
BuildRequires:  pkgconfig(vulkan)
BuildRequires:  pkgconfig(libdrm)
Recommends:     %{name}%{?_isa} = %{version}-%{release}
Requires:       %{name}-libs%{?_isa} = %{version}-%{release}

%description plugin-vulkan
This package contains the PipeWire spa plugin for vulkan.
%endif

%if %{with pulse}
%package pulseaudio
Summary:        PipeWire PulseAudio implementation
License:        MIT
Recommends:     %{name}%{?_isa} = %{version}-%{release}
Requires:       %{name}-libs%{?_isa} = %{version}-%{release}
Conflicts:      pulseaudio
Conflicts:      %{name}-libpulse < 0.3.13-6
Conflicts:      %{name}-pulseaudio < 0.3.13-6
Supplements:    %{name} = %{version}-%{release}
Obsoletes:      pulseaudio < 14.2-3
Obsoletes:      pulseaudio-esound-compat < 14.2-3
Obsoletes:      pulseaudio-module-bluetooth < 14.2-3
Obsoletes:      pulseaudio-module-gconf < 14.2-3
Obsoletes:      pulseaudio-module-gsettings < 14.2-3
Obsoletes:      pulseaudio-module-jack < 14.2-3
Obsoletes:      pulseaudio-module-lirc < 14.2-3
Obsoletes:      pulseaudio-module-x11 < 14.2-3
Obsoletes:      pulseaudio-module-zeroconf < 14.2-3
Obsoletes:      pulseaudio-qpaeq < 14.2-3

Provides:       pulseaudio-daemon
Conflicts:      pulseaudio-daemon
Provides:       pulseaudio-module-bluetooth
Provides:       pulseaudio-module-jack

%description pulseaudio
This package provides a PulseAudio implementation based on PipeWire
%endif

%if %{with v4l2}
%package v4l2
Summary:        PipeWire media server v4l2 LD_PRELOAD support
License:        MIT
Recommends:     %{name}%{?_isa} = %{version}-%{release}
Requires:       %{name}-libs%{?_isa} = %{version}-%{release}

%description v4l2
This package contains an LD_PRELOAD library that redirects v4l2 applications to
PipeWire.
%endif

%package module-x11
Summary:        PipeWire media server x11 support
License:        MIT
Recommends:     %{name}%{?_isa} = %{version}-%{release}
Requires:       %{name}-libs%{?_isa} = %{version}-%{release}

%description module-x11
This package contains X11 bell support for PipeWire.

%if %{with ffado}
%package module-ffado
Summary:        PipeWire media server ffado support
License:        MIT AND GPL-2.0-only OR GPL-3.0-only
BuildRequires:  libffado-devel
Recommends:     %{name}%{?_isa} = %{version}-%{release}
Requires:       %{name}-libs%{?_isa} = %{version}-%{release}

%description module-ffado
This package contains the FFADO support for PipeWire.
%endif

%if %{with roc}
%package module-roc
Summary:        PipeWire media server ROC support
License:        MIT AND MPL-2.0 AND LGPL-2.1-or-later AND CECILL-C
BuildRequires:  roc-toolkit-devel
BuildRequires:  libunwind-devel
BuildRequires:  openfec-devel
BuildRequires:  sox-devel
Recommends:     %{name}%{?_isa} = %{version}-%{release}
Requires:       %{name}-libs%{?_isa} = %{version}-%{release}

%description module-roc
This package contains the ROC support for PipeWire.
%endif

%if %{with libmysofa}
%package module-filter-chain-sofa
Summary:        PipeWire media server sofa filter-chain support
License:        MIT AND BSD-3-Clause
BuildRequires:  libmysofa-devel
Recommends:     %{name}%{?_isa} = %{version}-%{release}
Requires:       %{name}-libs%{?_isa} = %{version}-%{release}

%description module-filter-chain-sofa
This package contains the mysofa support for PipeWire filter-chain.
%endif

%if %{with lv2}
%package module-filter-chain-lv2
Summary:        PipeWire media server lv2 filter-chain support
License:        MIT
%if %{with lv2}
BuildRequires:  lilv-devel
%endif
Recommends:     %{name}%{?_isa} = %{version}-%{release}
Requires:       %{name}-libs%{?_isa} = %{version}-%{release}

%description module-filter-chain-lv2
This package contains the mysofa support for PipeWire filter-chain.
%endif

%if %{with onnx}
%package module-filter-chain-onnx
Summary:        PipeWire media server ONNX filter-chain support
License:        MIT AND Apache-2.0 AND BSL-1.0 AND BSD-3-Clause
BuildRequires:  onnxruntime-devel
Recommends:     %{name}%{?_isa} = %{version}-%{release}
Requires:       %{name}-libs%{?_isa} = %{version}-%{release}

%description module-filter-chain-onnx
This package contains the ONNX support for PipeWire filter-chain.
%endif

%package config-rates
Summary:        PipeWire media server multirate configuration
License:        MIT
Recommends:     %{name}%{?_isa} = %{version}-%{release}
Requires:       %{name}-libs%{?_isa} = %{version}-%{release}

%description config-rates
This package contains the configuration files to support multiple
sample rates.

%package config-upmix
Summary:        PipeWire media server upmixing configuration
License:        MIT
Recommends:     %{name}%{?_isa} = %{version}-%{release}
Requires:       %{name}-libs%{?_isa} = %{version}-%{release}

%description config-upmix
This package contains the configuration files to support upmixing.

%package config-raop
Summary:        PipeWire configuration enabling the raop module
License:        MIT
Recommends:     %{name}%{?_isa} = %{version}-%{release}
Requires:       %{name}-libs%{?_isa} = %{version}-%{release}

%description config-raop
This package contains the configuration file to enable the RAOP module.

%prep
%oreon_sha256
echo '%{source1_hash}  %{SOURCE1}' | sha256sum -c -
%autosetup -p1 %{?snapdate:-n %{name}-%{gitcommit}}

%if %{with media-session}
mkdir subprojects/packagefiles
cp %{SOURCE1} subprojects/packagefiles/
%endif

%build
%meson \
    -D docs=enabled -D man=enabled \
%if %{with gstreamer}
    -D gstreamer=enabled \
%else
    -D gstreamer=disabled \
    -D gstreamer-device-provider=disabled \
%endif
%if %{with pulse}
    -D libpulse=enabled \
%else
    -D libpulse=disabled \
%endif
    -D libsystemd=enabled	\
    -D systemd-user-service=enabled 						\
    -D sdl2=disabled 								\
    -D audiotestsrc=disabled -D videotestsrc=disabled				\
    -D volume=disabled -D bluez5-codec-aptx=disabled 		  		\
    -D bluez5-codec-lc3plus=disabled -D bluez5-codec-lc3=enabled		\
    -D bluez5-codec-ldac-dec=disabled 						\
%ifarch s390x
    -D bluez5-codec-ldac=disabled						\
%endif
    -D session-managers=[] 							\
    -D rtprio-server=60 -D rtprio-client=55 -D rlimits-rtprio=70		\
    -D snap=disabled								\
%if !%{with jack}
    -D pipewire-jack=disabled \
%else
    -D jack-devel=true \
%endif
%if !%{with jackserver_plugin}
    -D jack=disabled \
%endif
%if !%{with libcamera_plugin}
    -D libcamera=disabled \
%endif
%if %{with alsa}
%else
    -D pipewire-alsa=disabled \
%endif
%if %{with vulkan}
    -D vulkan=enabled \
%endif
%if !%{with libmysofa}
    -D libmysofa=disabled \
%endif
%if !%{with lv2}
    -D lv2=disabled \
%endif
    %{!?with_onnx:-D onnxruntime=disabled}					\
    %{!?with_roc:-D roc=disabled}						\
    %{!?with_ffado:-D libffado=disabled}					\
    %{nil}
%meson_build

%install
install -p -D -m 0644 %{SOURCE1} %{buildroot}%{_sysusersdir}/pipewire.conf
%meson_install

install -d -m 0755 %{buildroot}%{_datadir}/pipewire/pipewire.conf.d/
install -d -m 0755 %{buildroot}%{_datadir}/pipewire/client.conf.d/

%if %{with jack}
mkdir -p %{buildroot}%{_sysconfdir}/ld.so.conf.d/
echo %{_libdir}/pipewire-%{apiversion}/jack/ > %{buildroot}%{_sysconfdir}/ld.so.conf.d/pipewire-jack-%{_arch}.conf
%else
rm %{buildroot}%{_datadir}/pipewire/jack.conf
rm %{buildroot}%{_mandir}/man1/pw-jack.1
rm %{buildroot}%{_mandir}/man5/pipewire-jack.conf.5

%endif

%if %{with alsa}
mkdir -p %{buildroot}%{_sysconfdir}/alsa/conf.d/
cp %{buildroot}%{_datadir}/alsa/alsa.conf.d/50-pipewire.conf \
        %{buildroot}%{_sysconfdir}/alsa/conf.d/50-pipewire.conf
cp %{buildroot}%{_datadir}/alsa/alsa.conf.d/99-pipewire-default.conf \
        %{buildroot}%{_sysconfdir}/alsa/conf.d/99-pipewire-default.conf

%endif

%if ! %{with pulse}
rm %{buildroot}%{_bindir}/pipewire-pulse
rm %{buildroot}%{_userunitdir}/pipewire-pulse.*
rm %{buildroot}%{_datadir}/pipewire/pipewire-pulse.conf

%endif

%if %{with pulse}
install -d -m 0755 %{buildroot}%{_datadir}/pipewire/pipewire-pulse.conf.d/

ln -s ../pipewire-pulse.conf.avail/20-upmix.conf \
		%{buildroot}%{_datadir}/pipewire/pipewire-pulse.conf.d/20-upmix.conf
%endif

ln -s ../pipewire.conf.avail/10-rates.conf \
		%{buildroot}%{_datadir}/pipewire/pipewire.conf.d/10-rates.conf

ln -s ../pipewire.conf.avail/20-upmix.conf \
		%{buildroot}%{_datadir}/pipewire/pipewire.conf.d/20-upmix.conf
ln -s ../client.conf.avail/20-upmix.conf \
		%{buildroot}%{_datadir}/pipewire/client.conf.d/20-upmix.conf

ln -s ../pipewire.conf.avail/50-raop.conf \
		%{buildroot}%{_datadir}/pipewire/pipewire.conf.d/50-raop.conf
%oreon_autosplit \
  config:%{_sysconfdir}/security/limits.d/*.conf \
  config:%{_sysconfdir}/alsa/conf.d/*.conf \
  config-rates:%{_datadir}/pipewire/pipewire.conf.d/10-rates.conf \
  config-upmix:%{_datadir}/pipewire/*.conf.d/20-upmix.conf \
  config-raop:%{_datadir}/pipewire/pipewire.conf.d/50-raop.conf \
  opt:gstreamer:%{_libdir}/gstreamer-1.0 \
  doc:%{_datadir}/doc/pipewire/html \
  opt:alsa:%{_libdir}/alsa-lib \
  opt:alsa:%{_datadir}/alsa \
  opt:alsa:%{_sysconfdir}/alsa \
  opt:jack-audio-connection-kit:%{_sysconfdir}/ld.so.conf.d/pipewire-jack-*.conf \
  opt:jack-audio-connection-kit-devel:%{_includedir}/jack \
  opt:jack-audio-connection-kit-devel:%{_libdir}/pipewire-%{apiversion}/jack/libjack*.so \
  opt:jack-audio-connection-kit-devel:%{_libdir}/pkgconfig/jack*.pc \
  opt:jack-audio-connection-kit-libs:%{_bindir}/pw-jack \
  opt:jack-audio-connection-kit-libs:%{_mandir}/man1/pw-jack.* \
  opt:jack-audio-connection-kit-libs:%{_libdir}/pipewire-%{apiversion}/jack \
  opt:jack-audio-connection-kit-libs:%{_datadir}/pipewire/jack.conf \
  opt:jack-audio-connection-kit-libs:%{_mandir}/man5/pipewire-jack.conf.* \
  opt:plugin-jack:%{_libdir}/pipewire-%{apiversion}/libpipewire-module-jack*.so \
  opt:plugin-jack:%{_libdir}/spa-%{spaversion}/jack \
  opt:plugin-libcamera:%{_libdir}/spa-%{spaversion}/libcamera \
  opt:plugin-vulkan:%{_libdir}/spa-%{spaversion}/vulkan \
  opt:pulseaudio:%{_bindir}/pipewire-pulse \
  opt:pulseaudio:%{_userunitdir}/pipewire-pulse.* \
  opt:pulseaudio:%{_datadir}/pipewire/pipewire-pulse.conf* \
  opt:pulseaudio:%{_datadir}/glib-2.0/schemas/org.freedesktop.pulseaudio.gschema.xml \
  opt:pulseaudio:%{_libdir}/pipewire-%{apiversion}/libpipewire-module-protocol-pulse.so \
  opt:pulseaudio:%{_mandir}/man1/pipewire-pulse.* \
  opt:pulseaudio:%{_mandir}/man5/pipewire-pulse.conf.* \
  opt:pulseaudio:%{_mandir}/man7/pipewire-pulse* \
  opt:v4l2:%{_bindir}/pw-v4l2 \
  opt:v4l2:%{_libdir}/pipewire-%{apiversion}/v4l2 \
  opt:v4l2:%{_mandir}/man1/pw-v4l2.* \
  module-x11:%{_libdir}/pipewire-%{apiversion}/libpipewire-module-x11-bell.so \
  opt:module-ffado:%{_libdir}/pipewire-%{apiversion}/libpipewire-module-ffado-driver.so \
  opt:module-roc:%{_libdir}/pipewire-%{apiversion}/libpipewire-module-roc-*.so \
  opt:module-filter-chain-sofa:%{_libdir}/spa-%{spaversion}/filter-graph/libspa-filter-graph-plugin-sofa.so \
  opt:module-filter-chain-lv2:%{_libdir}/spa-%{spaversion}/filter-graph/libspa-filter-graph-plugin-lv2.so \
  opt:module-filter-chain-onnx:%{_libdir}/spa-%{spaversion}/filter-graph/libspa-filter-graph-plugin-onnx.so \
  utils:%{_bindir}/pw-* \
  utils:%{_bindir}/spa-* \
  utils:%{_mandir}/man1/pw-* \
  utils:%{_mandir}/man1/spa-* \
  libs:%{_libdir}/libpipewire-*.so.* \
  libs:%{_libdir}/pipewire-%{apiversion} \
  libs:%{_libdir}/spa-%{spaversion} \
  libs:%{_datadir}/alsa-card-profile \
  libs:%{_datadir}/spa-0.2 \
  libs:%{_prefix}/lib/udev \
  libs:%{_datadir}/pipewire/client.conf* \
  libs:%{_mandir}/man5/pipewire-client.conf.* \
  libs:%{_mandir}/man7 \
  libs:%{_datadir}/locale

%check
%meson_test || TESTS_ERROR=$?
if [ "${TESTS_ERROR}" != "" ]; then
echo "test failed"
%{!?tests_nonfatal:exit $TESTS_ERROR}
fi

%post
%systemd_user_post pipewire.service
%systemd_user_post pipewire.socket

%triggerun -- %{name} < 0.3.6-2
systemctl --no-reload preset --global pipewire.socket >/dev/null 2>&1 || :

%if %{with pulse}
%post pulseaudio
%systemd_user_post pipewire-pulse.service
%systemd_user_post pipewire-pulse.socket
%endif

%oreon_files
%license LICENSE COPYING
%doc README.md NEWS
%dir %{_datadir}/pipewire/
%dir %{_datadir}/pipewire/pipewire.conf.d/

%oreon_files libs
%license LICENSE COPYING
%doc README.md
%dir %{_datadir}/alsa-card-profile/
%dir %{_datadir}/alsa-card-profile/mixer/
%dir %{_datadir}/spa-0.2/
%dir %{_libdir}/spa-%{spaversion}
%dir %{_datadir}/pipewire/client.conf.d/

%if %{with gstreamer}
%oreon_files gstreamer
%endif

%oreon_files devel

%oreon_files doc
%doc README.md NEWS

%oreon_files utils

%if %{with alsa}
%oreon_files alsa
%endif

%if %{with jack}
%oreon_files jack-audio-connection-kit-libs

%oreon_files jack-audio-connection-kit

%oreon_files jack-audio-connection-kit-devel
%endif

%if %{with jackserver_plugin}
%oreon_files plugin-jack
%endif

%if %{with libcamera_plugin}
%oreon_files plugin-libcamera
%endif

%if %{with vulkan}
%oreon_files plugin-vulkan
%endif

%if %{with pulse}
%oreon_files pulseaudio
%dir %{_datadir}/pipewire/pipewire-pulse.conf.d/
%endif

%if %{with v4l2}
%oreon_files v4l2
%endif

%oreon_files module-x11

%if %{with ffado}
%oreon_files module-ffado
%endif

%if %{with roc}
%oreon_files module-roc
%endif

%if %{with libmysofa}
%oreon_files module-filter-chain-sofa
%endif

%if %{with lv2}
%oreon_files module-filter-chain-lv2
%endif

%if %{with onnx}
%oreon_files module-filter-chain-onnx
%endif

%oreon_files config-rates

%oreon_files config-upmix

%oreon_files config-raop


%changelog
%autochangelog
