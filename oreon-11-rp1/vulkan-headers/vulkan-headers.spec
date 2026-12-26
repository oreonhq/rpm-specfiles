# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 836b7b577972bbc7b263a0f42471dae3763f73b1c9936c07995abf53daaaa182

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name: vulkan-headers
Version: 1.4.372
Release: 1%{?dist}
Summary: Vulkan Header files and API registry
License: Apache-2.0
URL: https://github.com/KhronosGroup/Vulkan-Headers
Source0: %{url}/archive/refs/tags/v%{version}.tar.gz#/Vulkan-Headers-%{version}.tar.gz

BuildArch: noarch
Provides: cmake(VulkanHeaders) = %{version}

BuildRequires: oreon-rpm-macros
BuildRequires: cmake
BuildRequires: ninja-build
BuildRequires: gcc
BuildRequires: gcc-c++

%description
Vulkan Header files and API registry

%prep
%oreon_sha256

%autosetup -n Vulkan-Headers-%{version} -p1

%build
%cmake \
    -G Ninja \
    -DCMAKE_INSTALL_LIBDIR=%{_libdir} \
    %{nil}
%cmake_build

%install
%cmake_install

%check
test -f %{buildroot}%{_includedir}/vulkan/vulkan.h
test -f %{buildroot}%{_datadir}/vulkan/registry/vk.xml

%files
%license LICENSE.md
%doc README.md
%{_includedir}/vulkan/
%{_includedir}/vk_video/
%dir %{_datadir}/vulkan/
%dir %{_datadir}/cmake/VulkanHeaders/
%{_datadir}/vulkan/registry/
%{_datadir}/cmake/VulkanHeaders/*.cmake

%changelog
%autochangelog
