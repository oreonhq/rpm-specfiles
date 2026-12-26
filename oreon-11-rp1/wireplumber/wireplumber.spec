# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash b5da3bbcd2c4f5cbb2527533718403b4414fd4c3e7a334cc2e4f5f5da3ee97aa
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           wireplumber
Version:        0.5.21
Release:        1%{?dist}
Summary:        Session and policy manager implementation for PipeWire
License:        MIT
URL:            https://pipewire.pages.freedesktop.org/wireplumber
Source0:        https://gitlab.freedesktop.org/pipewire/wireplumber/-/archive/%{version}/wireplumber-%{version}.tar.gz

BuildRequires:  oreon-rpm-macros
BuildRequires:  clang
BuildRequires:  meson
BuildRequires:  pkgconf
BuildRequires:  gettext
BuildRequires:  doxygen
BuildRequires:  python3-lxml
BuildRequires:  glib2-devel
BuildRequires:  gobject-introspection-devel
BuildRequires:  lua-devel
BuildRequires:  pipewire-devel
BuildRequires:  systemd-devel
BuildRequires:  systemd-rpm-macros

Requires:       pipewire
Provides:       pipewire-session-manager = %{version}-%{release}

%description
WirePlumber is a modular session and policy manager for PipeWire and a
GObject-based high-level library that wraps the PipeWire API.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description devel
Headers and libraries for developing applications that use WirePlumber.

%prep
%oreon_sha256
%autosetup -p1

%build
%meson \
    -Dsystem-lua=true \
    -Ddoc=disabled \
    -Dintrospection=enabled \
    -Dsystemd=enabled \
    -Dsystemd-user-service=true \
    -Delogind=disabled
%meson_build

%install
%meson_install
%oreon_autosplit

%ldconfig_scriptlets

%posttrans
%systemd_user_post %{name}.service

%preun
%systemd_user_preun %{name}.service

%oreon_files
%license LICENSE

%oreon_files devel

%changelog
%autochangelog
