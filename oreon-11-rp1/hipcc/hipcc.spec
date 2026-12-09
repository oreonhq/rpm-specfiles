# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash db317aadb90366b61af0fd93b0ccf3cefe70a18e4e37c23744d968ea6f900654

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           hipcc
Version:        10.1.0
Release:        1%{?dist}
Summary:        HIP compiler driver
License:        MIT
URL:            https://github.com/ROCm/llvm-project
Source0:        https://github.com/ROCm/llvm-project/archive/therock-10.1.tar.gz#/llvm-project-%{version}.tar.gz

ExclusiveArch:  x86_64
BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  gcc-c++
BuildRequires:  clang
BuildRequires:  compiler-rt
BuildRequires:  lld

Requires:       clang
Requires:       compiler-rt
Requires:       lld
Requires:       rocm-device-libs

%description
Compiler driver and hipconfig tool used to build HIP programs for AMD GPUs.

%prep
%oreon_sha256
%setup -q -n llvm-project-therock-10.1
sed -i 's|/opt/rocm|/usr|g' amd/hipcc/src/hipBin_base.h amd/hipcc/src/hipBin_amd.h
sed -i -e '/hipClangPath \/= "lib";/,/hipClangPath \/= "bin";/c\    hipClangPath = "/usr/bin";' -e 's|"amdgcn/bitcode"|"lib/amdgcn/bitcode"|g' amd/hipcc/src/hipBin_amd.h

%build
cd amd/hipcc
%cmake
%cmake_build

%install
cd amd/hipcc
%cmake_install
rm -rf %{buildroot}/usr/hip
rm -f %{buildroot}%{_docdir}/hipcc/LICENSE.txt

%check
amd/hipcc/%{_vpath_builddir}/hipcc --version

%files
%license amd/hipcc/LICENSE.txt
%doc amd/hipcc/README.md
%{_bindir}/hipcc
%{_bindir}/hipconfig

%changelog
%autochangelog
