# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 0a1988dff6fee52a238544187c58a843091d054b2c93bcb559cb505153930153
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

%global         majorminor      1.0

Name:           gstreamer1-plugin-libav
Version:        1.28.10
Release:        1%{?dist}
Summary:        GStreamer FFmpeg plugin

License:        LGPL-2.1-or-later
URL:            http://gstreamer.freedesktop.org/
%if 0%{?gitrel}
Source0:        gst-libav-%{version}.tar.xz
%else
Source0:        https://gstreamer.freedesktop.org/src/gst-libav/gst-libav-%{version}.tar.xz
%endif

BuildRequires:  oreon-rpm-macros
BuildRequires:  clang
BuildRequires:  gcc
BuildRequires:  meson >= 1.4
BuildRequires:  gstreamer1-devel >= %{version}
BuildRequires:  gstreamer1-plugins-base-devel >= %{version}
BuildRequires:  ffmpeg-free-devel
BuildRequires:  orc-devel

%description
GStreamer is a streaming media framework, based on graphs of filters which
operate on media data. Applications using this library can do anything
from real-time sound processing to playing videos, and just about anything
else media-related.  Its plugin-based architecture means that new data
types or processing capabilities can be added simply by installing new
plugins.

This package provides the FFmpeg GStreamer plugin.

%prep
%oreon_sha256
%setup -q -n gst-libav-%{version}

%build
%meson \
  -D package-name='Oreon GStreamer-plugin-libav package' \
  -D package-origin='https://oreonhq.com' \
  -D doc=disabled \
  -D tests=disabled
%meson_build

%install
%meson_install
%oreon_autosplit

%oreon_files
%license COPYING
%doc README.md ChangeLog RELEASE

%changelog
%autochangelog
