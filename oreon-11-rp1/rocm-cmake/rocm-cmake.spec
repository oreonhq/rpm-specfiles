# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 41b034780028684a3ee281fcc2b8ed0573a64b55a5ef38d10bb59deddd3d9710

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           rocm-cmake
Version:        10.1.0
Release:        1%{?dist}
Summary:        CMake modules for ROCm packages
License:        MIT
URL:            https://github.com/ROCm/rocm-cmake
Source0:        https://github.com/ROCm/rocm-cmake/archive/therock-10.1.tar.gz#/rocm-cmake-%{version}.tar.gz
Patch0:         rocm-cmake-6.1.1-no-rocmchecks-warnings.patch

BuildArch:      noarch
BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build

Provides:       cmake(ROCmCMakeBuildTools) = %{version}

%description
CMake modules used to build the ROCm stack, including ROCmCMakeBuildTools.

%prep
%oreon_sha256
%autosetup -n rocm-cmake-therock-10.1 -p1
sed -i '/rocm_setup_license()/d' CMakeLists.txt

%build
%cmake
%cmake_build

%install
%cmake_install

%files
%license LICENSE
%doc README.md CHANGELOG.md
%{_datadir}/rocmcmakebuildtools/
%{_datadir}/rocm/

%changelog
%autochangelog
