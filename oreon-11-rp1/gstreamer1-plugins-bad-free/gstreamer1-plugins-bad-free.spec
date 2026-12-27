# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash d1f977b31a955f2e4056bf76e4140aedb6514dd4ac6cf827677053b6778b37ae
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

%global         majorminor 1.0
%global         _gobject_introspection  1.31.1

%bcond aom 1
%bcond extras 0
%global         majorminor 1.0
%global         _gobject_introspection  1.31.1

%bcond aom 1
%bcond extras 0
%bcond opencv %{?with_bootstrap:0}%{!?with_bootstrap:1}
%bcond openh264 1
%bcond svtav1 1
%bcond webrtc 1
%bcond webrtc1 0
%ifnarch s390x
%bcond dc1394 1
%bcond ldac 1
%endif
%ifnarch %{ix86} riscv64 s390x
%bcond onnx 0
%endif
%ifarch x86_64
%bcond vpl 0
%endif

Name:           gstreamer1-plugins-bad-free
Version:        1.28.10
Release:        1%{?dist}
Summary:        GStreamer streaming media framework "bad" plugins

License:        LGPL-2.1-or-later AND LGPL-2.0-or-later AND (MIT OR LGPL-2.1-or-later) AND MPL-1.1 AND BSD-2-Clause AND BSD-3-Clause AND BSD-2-Clause-Views AND (BSD-2-Clause AND DOC) AND MIT-Festival AND (LGPL-2.0-or-later AND LicenseRef-Oreon-Public-Domain) AND (MPL-1.1 OR LGPL-2.0-or-later OR MIT) AND BSD-3-Clause WITH AdditionRef-Dart AND MIT AND GPL-2.0-only WITH Linux-syscall-note
URL:            http://gstreamer.freedesktop.org/
%if 0%{?gitrel}
Source0:        gst-plugins-bad-%{version}.tar.xz
%else
Source0:        https://gstreamer.freedesktop.org/src/gst-plugins-bad/gst-plugins-bad-%{version}.tar.xz
%endif

Patch0:          openh264-add-license-file.patch

BuildRequires: oreon-rpm-macros
BuildRequires: clang
BuildRequires: gcc-c++
BuildRequires:  meson >= 0.48.0
%ifarch x86_64
BuildRequires:  libatomic
%endif
BuildRequires:  gstreamer1-devel >= %{version}
BuildRequires:  gstreamer1-plugins-base-devel >= %{version}

BuildRequires:  check
BuildRequires:  gettext-devel
BuildRequires:  libXt-devel
BuildRequires:  gobject-introspection-devel >= %{_gobject_introspection}

BuildRequires:  bzip2-devel
BuildRequires:  exempi-devel
BuildRequires:  glslc
BuildRequires:  gsm-devel
BuildRequires:  pkgconfig(bluez) >= 5.0
BuildRequires:  pkgconfig(dvdnav)
BuildRequires:  pkgconfig(dvdread)
BuildRequires:  pkgconfig(fdk-aac)
BuildRequires:  pkgconfig(gtk+-wayland-3.0)
BuildRequires:  pkgconfig(gudev-1.0)
BuildRequires:  pkgconfig(json-glib-1.0)
BuildRequires:  pkgconfig(lc3)
BuildRequires:  pkgconfig(lcms2)
BuildRequires:  pkgconfig(libdrm)
BuildRequires:  pkgconfig(libexif)
BuildRequires:  pkgconfig(libopenjp2)
BuildRequires:  pkgconfig(librsvg-2.0)
BuildRequires:  pkgconfig(libsrtp2)
BuildRequires:  pkgconfig(libusb-1.0)
BuildRequires:  pkgconfig(libva)
BuildRequires:  pkgconfig(libva-drm)
BuildRequires:  pkgconfig(libva-x11)
BuildRequires:  pkgconfig(libwebp)
BuildRequires:  pkgconfig(libwebpmux)
BuildRequires:  pkgconfig(openssl)
BuildRequires:  pkgconfig(opus)
BuildRequires:  pkgconfig(orc-0.4)
BuildRequires:  pkgconfig(sbc)
BuildRequires:  pkgconfig(sndfile)
BuildRequires:  pkgconfig(soundtouch)
BuildRequires:  pkgconfig(wayland-client)
BuildRequires:  pkgconfig(wayland-protocols)
BuildRequires:  pkgconfig(vulkan)
%if %{with aom}
BuildRequires:  pkgconfig(aom)
%endif
%if %{with dc1394}
BuildRequires:  pkgconfig(libdc1394-2)
%endif
%if %{with ldac}
BuildRequires:  pkgconfig(ldacBT-enc)
%endif
%if %{with onnx}
BuildRequires:  pkgconfig(libonnxruntime) >= 1.16.1
%endif
%if %{with opencv}
BuildRequires:  pkgconfig(opencv4)
%endif
%if %{with openh264}
BuildRequires:  pkgconfig(openh264)
%endif
%if %{with svtav1}
BuildRequires:  pkgconfig(SvtAv1Enc)
%endif
%if %{with vpl}
BuildRequires:  pkgconfig(vpl) >= 2.2
%endif
%if %{with webrtc}
%if %{with webrtc1}
BuildRequires:  pkgconfig(webrtc-audio-coding-1)
BuildRequires:  pkgconfig(webrtc-audio-processing-1)
%else
BuildRequires:  pkgconfig(webrtc-audio-processing-2)
%endif
%endif
%if %{with extras}
BuildRequires:  faad2-devel
BuildRequires:  flite-devel
BuildRequires:  game-music-emu-devel
BuildRequires:  ladspa-devel
BuildRequires:  libmpcdec-devel
BuildRequires:  librtmp-devel
BuildRequires:  pkgconfig(avtp)
BuildRequires:  pkgconfig(fluidsynth)
BuildRequires:  pkgconfig(libass)
BuildRequires:  pkgconfig(libbs2b)
BuildRequires:  pkgconfig(libchromaprint)
BuildRequires:  pkgconfig(libcurl)
BuildRequires:  pkgconfig(libdca)
BuildRequires:  pkgconfig(libmodplug)
BuildRequires:  pkgconfig(libopenmpt)
BuildRequires:  pkgconfig(libqrencode)
BuildRequires:  pkgconfig(libssh2)
BuildRequires:  pkgconfig(libxml-2.0)
BuildRequires:  pkgconfig(lilv-0)
BuildRequires:  pkgconfig(lrdf)
BuildRequires:  pkgconfig(microdns)
BuildRequires:  pkgconfig(mjpegtools) >= 2.0.0
BuildRequires:  pkgconfig(nice)
BuildRequires:  pkgconfig(openal)
BuildRequires:  pkgconfig(OpenEXR)
BuildRequires:  pkgconfig(spandsp) >= 0.0.6
BuildRequires:  pkgconfig(srt)
BuildRequires:  pkgconfig(vo-amrwbenc)
BuildRequires:  pkgconfig(wildmidi)
BuildRequires:  pkgconfig(zbar)
BuildRequires:  pkgconfig(zvbi-0.2)
BuildRequires:  pkgconfig(zxing)
%endif

Requires:       %{name}-libs%{?_isa} = %{version}-%{release}
Provides:       gstreamer1-vaapi = %{version}-%{release}
Obsoletes:      gstreamer1-vaapi < 1.26.11-2

Conflicts: gstreamer1-plugins-bad-freeworld < 1:1.26.3-3
Conflicts: %{name}-extras < %{version}-%{release}

%description
GStreamer is a streaming media framework, based on graphs of elements which
operate on media data.

This package contains plug-ins that aren't tested well enough, or the code
is not of good enough quality.

%if %{with extras}
%package extras
Summary:         Extra GStreamer "bad" plugins (less often used "bad" plugins)
Requires:        %{name}%{?_isa} = %{version}-%{release}

%description extras
GStreamer is a streaming media framework, based on graphs of elements which
operate on media data.

gstreamer-plugins-bad contains plug-ins that aren't tested well enough,
or the code is not of good enough quality.

This package (%{name}-extras) contains
extra "bad" plugins for sources (mythtv), sinks (fbdev) and
effects (pitch) which are not used very much and require additional
libraries to be installed.

%package zbar
Summary:         GStreamer "bad" plugins zbar plugin
Requires:        %{name}%{?_isa} = %{version}-%{release}

%description zbar
GStreamer is a streaming media framework, based on graphs of elements which
operate on media data.

gstreamer-plugins-bad contains plug-ins that aren't tested well enough,
or the code is not of good enough quality.

This package (%{name}-zbar) contains the zbar
plugin which allows decode bar codes.

%package fluidsynth
Summary:         GStreamer "bad" plugins fluidsynth plugin
Requires:        %{name}%{?_isa} = %{version}-%{release}
Requires:        soundfont2-default

%description fluidsynth
GStreamer is a streaming media framework, based on graphs of elements which
operate on media data.

gstreamer-plugins-bad contains plug-ins that aren't tested well enough,
or the code is not of good enough quality.

This package (%{name}-fluidsynth) contains the fluidsynth
plugin which allows playback of midi files.

%package lv2
Summary:         GStreamer "bad" plugins LV2 plugin
Requires:        %{name}%{?_isa} = %{version}-%{release}
Conflicts:       %{name}-extras < 1.26.2-2

%description lv2
GStreamer is a streaming media framework, based on graphs of elements which
operate on media data.

gstreamer-plugins-bad contains plug-ins that aren't tested well enough,
or the code is not of good enough quality.

This package (%{name}-lv2) contains the lv2 plugin which allows using
LV2 audio plugins (which need to be installed separately).

%package wildmidi
Summary:         GStreamer "bad" plugins wildmidi plugin
Requires:        %{name}%{?_isa} = %{version}-%{release}

%description wildmidi
GStreamer is a streaming media framework, based on graphs of elements which
operate on media data.

gstreamer-plugins-bad contains plug-ins that aren't tested well enough,
or the code is not of good enough quality.

This package (%{name}-wildmidi) contains the wildmidi
plugin which allows playback of midi files.
%endif

%if %{with opencv}
%package opencv
Summary:         GStreamer "bad" plugins OpenCV plugins
Requires:        %{name}%{?_isa} = %{version}-%{release}
Requires:        opencv-data

%description opencv
GStreamer is a streaming media framework, based on graphs of elements which
operate on media data.

gstreamer-plugins-bad contains plug-ins that aren't tested well enough,
or the code is not of good enough quality.

This package (%{name}-opencv) contains the OpenCV plugins.
%endif

%if %{with openh264}
%package -n gstreamer1-plugin-openh264
Summary:        GStreamer OpenH264 plugin
License:        LGPL-2.0-or-later AND BSD-2-Clause
Suggests:       openh264%{_isa}

%description -n gstreamer1-plugin-openh264
GStreamer is a streaming media framework, based on graphs of elements which
operate on media data.

This package contains the OpenH264 plugin.
%endif

%package libs
Summary:        Runtime libraries for the GStreamer media framework "bad" plug-ins

%description libs
GStreamer is a streaming media framework, based on graphs of elements which
operate on media data.

This package contains the runtime libraries for plugins that
aren't tested well enough, or the code is not of good enough quality.

%package devel
Summary:        Development files for the GStreamer media framework "bad" plug-ins
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       gstreamer1-plugins-base-devel

%description devel
GStreamer is a streaming media framework, based on graphs of elements which
operate on media data.

This package contains the development files for the plug-ins that
aren't tested well enough, or the code is not of good enough quality.

%prep
%oreon_sha256
%autosetup -n gst-plugins-bad-%{version} -p3

%build
%meson \
    -D package-name="Oreon GStreamer-plugins-bad package" \
    -D package-origin="https://oreonhq.com" \
    -D gpl=enabled \
    -D doc=disabled \
    -D tests=disabled \
%if %{without aom}
    -D aom=disabled \
%endif
%if %{without dc1394}
    -D dc1394=disabled \
%endif
%if %{without ldac}
    -D ldac=disabled \
%endif
%if %{without onnx}
    -D onnx=disabled \
%endif
%if %{without opencv}
    -D opencv=disabled \
%endif
%if %{without openh264}
    -D openh264=disabled \
%endif
%if %{without svtav1}
    -D svtav1=disabled \
%endif
%if %{without vpl}
    -D msdk=disabled \
    -D qsv=disabled \
%endif
%if %{without webrtc1}
    -D isac=disabled \
%endif
%if %{without webrtc}
    -D webrtcdsp=disabled \
%endif
%if %{without extras}
    -D assrender=disabled \
    -D avtp=disabled \
    -D bs2b=disabled \
    -D chromaprint=disabled \
    -D curl=disabled -D curl-ssh2=disabled \
    -D d3dvideosink=disabled \
    -D decklink=disabled \
    -D directsound=disabled \
    -D dts=disabled \
    -D faad=disabled \
    -D fbdev=disabled \
    -D flite=disabled \
    -D fluidsynth=disabled \
    -D gme=disabled \
    -D ladspa=disabled \
    -D ldac=disabled \
    -D lv2=disabled \
    -D microdns=disabled \
    -D modplug=disabled \
    -D mpeg2enc=disabled \
    -D mplex=disabled \
    -D musepack=disabled \
    -D openal=disabled \
    -D openexr=disabled \
    -D openmpt=disabled \
    -D qroverlay=disabled \
    -D rtmp=disabled \
    -D spandsp=disabled \
    -D srt=disabled \
    -D teletext=disabled \
    -D ttml=disabled \
    -D voamrwbenc=disabled \
    -D webrtc=disabled \
    -D wildmidi=disabled \
    -D zbar=disabled \
    -D zxing=disabled \
%endif
    -D aja=disabled \
    -D androidmedia=disabled \
    -D amfcodec=disabled \
    -D cuda-nvmm=disabled \
    -D directfb=disabled \
    -D directshow=disabled \
    -D faac=disabled \
    -D gs=disabled \
    -D iqa=disabled \
    -D lcevcdecoder=disabled \
    -D lcevcencoder=disabled \
    -D libde265=disabled \
    -D magicleap=disabled \
    -D mpeghdec=disabled \
    -D neon=disabled \
    -D nvcomp=disabled \
    -D nvdswrapper=disabled \
    -D openaptx=disabled \
    -D openni2=disabled \
    -D opensles=disabled \
    -D qt6d3d11=disabled \
    -D svthevcenc=disabled \
    -D svtjpegxs=disabled \
    -D tflite=disabled \
    -D tflite-edgetpu=disabled \
    -D tflite-vsi=disabled \
    -D tinyalsa=disabled \
    -D voaacenc=disabled \
    -D vmaf=disabled \
    -D wasapi=disabled -D wasapi2=disabled \
    -D wpe=disabled \
    -D wpe2=disabled \
    -D x11=disabled \
    -D x265=disabled \
    %{nil}

%meson_build

%install
%meson_install

%if %{with opencv}
rm -f $RPM_BUILD_ROOT%{_includedir}/gstreamer-%{majorminor}/gst/opencv/*
rm -f $RPM_BUILD_ROOT%{_libdir}/libgstopencv-%{majorminor}.so
%endif

mkdir -p $RPM_BUILD_ROOT%{_metainfodir}
cat > $RPM_BUILD_ROOT%{_metainfodir}/gstreamer-bad-free.metainfo.xml <<EOF
<?xml version="1.0" encoding="UTF-8"?>
<!-- Copyright 2013 Richard Hughes <richard@hughsie.com> -->
<component type="codec">
  <id>gstreamer-bad-free</id>
  <metadata_license>CC0-1.0</metadata_license>
  <name>GStreamer Multimedia Codecs - Extra</name>
  <summary>Multimedia playback for AIFF, DVB, GSM, MIDI, MXF and Opus</summary>
  <description>
    <p>
      This addon includes several additional codecs that are missing
      something - perhaps a good code review, some documentation, a set of
      tests, a real live maintainer, or some actual wide use.
      However, they might be good enough to play your media files.
    </p>
    <p>
      These codecs can be used to encode and decode media files where the
      format is not patent encumbered.
    </p>
    <p>
      A codec decodes audio and video for for playback or editing and is also
      used for transmission or storage.
      Different codecs are used in video-conferencing, streaming media and
      video editing applications.
    </p>
  </description>
  <keywords>
    <keyword>AIFF</keyword>
    <keyword>DVB</keyword>
    <keyword>GSM</keyword>
    <keyword>MIDI</keyword>
    <keyword>MXF</keyword>
    <keyword>Opus</keyword>
  </keywords>
  <url type="homepage">http://gstreamer.freedesktop.org/</url>
  <url type="bugtracker">https://bugzilla.gnome.org/enter_bug.cgi?product=GStreamer</url>
  <url type="help">http://gstreamer.freedesktop.org/documentation/</url>
  <url type="donation">http://www.gnome.org/friends/</url>
  <update_contact><!-- upstream-contact_at_email.com --></update_contact>
</component>
EOF

%if %{with openh264}
cat > $RPM_BUILD_ROOT%{_metainfodir}/gstreamer-openh264.metainfo.xml <<EOF
<?xml version="1.0" encoding="UTF-8"?>
<!-- Copyright 2015 Kalev Lember <klember@redhat.com> -->
<component type="codec">
  <id>gstreamer-openh264</id>
  <metadata_license>CC0-1.0</metadata_license>
  <name>GStreamer Multimedia Codecs - H.264</name>
  <summary>Multimedia playback for H.264</summary>
  <description>
    <p>
      This addon includes a codec for H.264 playback and encoding.
    </p>
    <p>
      These codecs can be used to encode and decode media files where the
      format is not patent encumbered.
    </p>
    <p>
      A codec decodes audio and video for playback or editing and is also
      used for transmission or storage.
      Different codecs are used in video-conferencing, streaming media and
      video editing applications.
    </p>
  </description>
  <url type="homepage">http://gstreamer.freedesktop.org/</url>
  <url type="bugtracker">https://bugzilla.gnome.org/enter_bug.cgi?product=GStreamer</url>
  <url type="help">http://gstreamer.freedesktop.org/documentation/</url>
  <url type="donation">http://www.gnome.org/friends/</url>
  <update_contact><!-- upstream-contact_at_email.com --></update_contact>
</component>
EOF
%endif
%oreon_autosplit \
  opt:lv2:%{_libdir}/gstreamer-%{majorminor}/libgstlv2.so \
  opt:zbar:%{_libdir}/gstreamer-%{majorminor}/libgstzbar.so \
  opt:fluidsynth:%{_libdir}/gstreamer-%{majorminor}/libgstfluidsynthmidi.so \
  opt:wildmidi:%{_libdir}/gstreamer-%{majorminor}/libgstwildmidi.so \
  opt:opencv:%{_libdir}/gstreamer-%{majorminor}/libgstopencv.so \
  opt:opencv:%{_libdir}/libgstopencv-%{majorminor}.so.* \
  opt:gstreamer1-plugin-openh264:%{_metainfodir}/gstreamer-openh264.metainfo.xml \
  opt:gstreamer1-plugin-openh264:%{_libdir}/gstreamer-%{majorminor}/libgstopenh264.so \
  opt:extras:%{_datadir}/gstreamer-%{majorminor}/presets/GstVoAmrwbEnc.prs \
  opt:extras:%{_libdir}/gstreamer-%{majorminor}/libgstassrender.so \
  opt:extras:%{_libdir}/gstreamer-%{majorminor}/libgstavtp.so \
  opt:extras:%{_libdir}/gstreamer-%{majorminor}/libgstbs2b.so \
  opt:extras:%{_libdir}/gstreamer-%{majorminor}/libgstchromaprint.so \
  opt:extras:%{_libdir}/gstreamer-%{majorminor}/libgstdecklink.so \
  opt:extras:%{_libdir}/gstreamer-%{majorminor}/libgstdtsdec.so \
  opt:extras:%{_libdir}/gstreamer-%{majorminor}/libgstflite.so \
  opt:extras:%{_libdir}/gstreamer-%{majorminor}/libgstgme.so \
  opt:extras:%{_libdir}/gstreamer-%{majorminor}/libgstladspa.so \
  opt:extras:%{_libdir}/gstreamer-%{majorminor}/libgstldac.so \
  opt:extras:%{_libdir}/gstreamer-%{majorminor}/libgstmicrodns.so \
  opt:extras:%{_libdir}/gstreamer-%{majorminor}/libgstmodplug.so \
  opt:extras:%{_libdir}/gstreamer-%{majorminor}/libgstmpeg2enc.so \
  opt:extras:%{_libdir}/gstreamer-%{majorminor}/libgstmplex.so \
  opt:extras:%{_libdir}/gstreamer-%{majorminor}/libgstmusepack.so \
  opt:extras:%{_libdir}/gstreamer-%{majorminor}/libgstonnx.so \
  opt:extras:%{_libdir}/gstreamer-%{majorminor}/libgstopenexr.so \
  opt:extras:%{_libdir}/gstreamer-%{majorminor}/libgstopenmpt.so \
  opt:extras:%{_libdir}/gstreamer-%{majorminor}/libgstqroverlay.so \
  opt:extras:%{_libdir}/gstreamer-%{majorminor}/libgstrtmp.so \
  opt:extras:%{_libdir}/gstreamer-%{majorminor}/libgstspandsp.so \
  opt:extras:%{_libdir}/gstreamer-%{majorminor}/libgstsrt.so \
  opt:extras:%{_libdir}/gstreamer-%{majorminor}/libgstteletext.so \
  opt:extras:%{_libdir}/gstreamer-%{majorminor}/libgstvoamrwbenc.so \
  opt:extras:%{_libdir}/gstreamer-%{majorminor}/libgstzxing.so \
  libs:%{_libdir}/libgst*-%{majorminor}.so.* \
  libs:%{_libdir}/girepository-1.0

%ldconfig_scriptlets

%oreon_files
%license COPYING
%doc AUTHORS NEWS README.md README.static-linking RELEASE REQUIREMENTS

%if %{with extras}
%oreon_files extras

%oreon_files lv2

%oreon_files zbar

%oreon_files fluidsynth

%oreon_files wildmidi
%endif

%if %{with opencv}
%oreon_files opencv
%endif

%if %{with openh264}
%oreon_files -n gstreamer1-plugin-openh264
%license COPYING
%license ext/openh264/LICENSE
%endif

%oreon_files libs
%license COPYING

%oreon_files devel


%changelog
%autochangelog
