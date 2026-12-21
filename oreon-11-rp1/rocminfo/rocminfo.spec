# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 057f8fcb4fc82d520f266014d6bfb53fb6d5e9413d9e4d71466026696d2c32d1

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           rocminfo
Version:        10.1.0
Release:        1%{?dist}
Summary:        ROCm agent enumeration tool
License:        NCSA
URL:            https://github.com/ROCm/rocm-systems
Source0:        https://github.com/ROCm/rocm-systems/releases/download/therock-10.1/rocminfo.tar.gz#/rocminfo-%{version}.tar.gz

ExclusiveArch:  x86_64
BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  gcc-c++
BuildRequires:  python3
%ifarch x86_64
BuildRequires:  rocr-runtime-devel
%endif

Requires:       rocr-runtime%{?_isa}
Requires:       python3

%description
Command-line tools that list HSA agents and enumerate AMD GPU targets.

%prep
%oreon_sha256
%autosetup -n rocminfo -p1
sed -i 's/-Werror//g' CMakeLists.txt

%build
%cmake
%cmake_build

%install
%cmake_install

%check
test -x %{_vpath_builddir}/rocminfo
test -e %{_vpath_builddir}/rocm_agent_enumerator

%files
%license License.txt
%{_docdir}/%{name}
%{_bindir}/rocminfo
%{_bindir}/rocm_agent_enumerator

%changelog
%autochangelog
