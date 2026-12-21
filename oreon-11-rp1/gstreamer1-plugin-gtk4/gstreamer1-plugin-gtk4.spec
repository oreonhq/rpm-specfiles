# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 9d22a27972c25e706b428e78356458446314c70eb31aef07d4a32b843a6dea94
%global source1_hash a373210f4a7518e53c3a7ec1bd8ae13b7a6997ce7282a05bf0e30ba4676d07ad
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: gstreamer1-plugin-gtk4
Version: 0.15.2
Release: 1%{?dist}
Summary: GStreamer GTK 4 sink element
License: MPL-2.0 AND MIT AND (Apache-2.0 OR MIT) AND (Unlicense OR MIT)
URL: https://crates.io/crates/gst-plugin-gtk4
Source0: https://static.crates.io/crates/gst-plugin-gtk4/gst-plugin-gtk4-%{version}.crate
Source1: gst-plugin-gtk4-%{version}-vendor.tar.xz

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: make
BuildRequires: cargo
BuildRequires: rust
BuildRequires: cargo-c
BuildRequires: pkgconfig(gstreamer-1.0)
BuildRequires: pkgconfig(gstreamer-base-1.0)
BuildRequires: pkgconfig(gstreamer-video-1.0)
BuildRequires: pkgconfig(gstreamer-gl-1.0)
BuildRequires: pkgconfig(gstreamer-allocators-1.0)
BuildRequires: pkgconfig(gstreamer-plugins-base-1.0)
BuildRequires: pkgconfig(gtk4)
BuildRequires: pkgconfig(wayland-client)
BuildRequires: pkgconfig(egl)
BuildRequires: pkgconfig(x11)
%endif

%description
GStreamer GTK 4 sink element. It provides the gtk4paintablesink element used to
render video into GTK 4 applications.

%prep
%oreon_sha256
echo '%{source1_hash}  %{SOURCE1}' | sha256sum -c -
%autosetup -n gst-plugin-gtk4-%{version} -p1
tar -xf %{SOURCE1}

%build
%oreon_cargo_prep vendor
cargo cbuild --release --offline --locked --features dmabuf,gtk_v4_20,v1_28,waylandegl,x11egl,x11glx

%install
cargo cinstall --release --offline --locked --features dmabuf,gtk_v4_20,v1_28,waylandegl,x11egl,x11glx --destdir %{buildroot} --prefix %{_prefix} --libdir %{_libdir}
rm -f %{buildroot}%{_libdir}/gstreamer-1.0/libgstgtk4.a
%oreon_filelist

%files -f %{_builddir}/%{name}.files
%license LICENSE-MPL-2.0
%doc README.md
