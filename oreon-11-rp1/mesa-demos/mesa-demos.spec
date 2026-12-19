# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash f8884ea0e130c12f752a039dfa96c2f714201e28753077878df6879f89f46680
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           mesa-demos
Version:        9.0.0
Release:        1%{?dist}
Summary:        Collection of OpenGL and Mesa demos and test programs
License:        MIT
URL:            https://gitlab.freedesktop.org/mesa/demos
Source0:        %{url}/-/archive/mesa-demos-%{version}/demos-mesa-demos-%{version}.tar.gz

BuildRequires:  oreon-rpm-macros
BuildRequires:  clang
BuildRequires:  meson
BuildRequires:  pkgconf
BuildRequires:  glslang
BuildRequires:  wayland-devel
BuildRequires:  wayland-protocols-devel
BuildRequires:  freeglut-devel
BuildRequires:  glew-devel
BuildRequires:  libdecor-devel
BuildRequires:  libX11-devel
BuildRequires:  libXext-devel
BuildRequires:  libxkbcommon-devel
BuildRequires:  libxkbcommon-x11-devel
BuildRequires:  mesa-libGL-devel
BuildRequires:  mesa-libEGL-devel
BuildRequires:  mesa-libGLES-devel
BuildRequires:  mesa-libgbm-devel
BuildRequires:  libdrm-devel
BuildRequires:  vulkan-headers
BuildRequires:  vulkan-loader-devel

Requires:       %{name}-core = %{version}-%{release}

%description
A collection of OpenGL and Mesa demos and test programs.

%package core
Summary:        Most useful utilities from %{name}
Provides:       mesa-utils = %{version}-%{release}
Provides:       glx-utils = %{version}-%{release}

%description core
The most useful utilities from the Mesa demos collection, such as glxinfo,
eglinfo and glxgears.

%prep
%oreon_sha256
%autosetup -p1 -n demos-mesa-demos-%{version}

%build
%meson \
    --auto-features=auto \
    -Dlibdrm=enabled \
    -Dx11=enabled \
    -Dwayland=enabled \
    -Dwith-system-data-files=true
%meson_build

%install
%meson_install
rm -f %{buildroot}%{_bindir}/line
%oreon_autosplit \
  'core:%{_bindir}/egl*' \
  'core:%{_bindir}/es2*' \
  'core:%{_bindir}/glx*' \
  core:%{_bindir}/peglgears \
  core:%{_bindir}/vkgears \
  core:%{_bindir}/xeglgears \
  core:%{_bindir}/xeglthreads \
  core:%{_datadir}/mesa-demos

%oreon_files
%doc README.rst

%oreon_files core

%changelog
%autochangelog
