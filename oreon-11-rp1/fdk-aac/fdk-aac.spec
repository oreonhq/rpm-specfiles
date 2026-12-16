# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 70b95857b958fb8f794489307a87845dde4cc1fcea060f3f29f40e4b2fe16c82
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           fdk-aac
Version:        3.0.0
Release:        1%{?dist}
Summary:        Fraunhofer FDK AAC codec library

License:        FDK-AAC
URL:            https://sourceforge.net/projects/opencore-amr/
Source0:        https://downloads.sourceforge.net/project/opencore-amr/fdk-aac/fdk-aac-%{version}.tar.gz

BuildRequires: oreon-rpm-macros
BuildRequires: clang
BuildRequires: gcc-c++
BuildRequires: cmake
BuildRequires: ninja-build

%description
A standalone library of the Fraunhofer FDK AAC code from Android.

%package        devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    devel
The %{name}-devel package contains libraries and header files for
developing applications that use %{name}.

%prep
%oreon_sha256
%autosetup -p1

%build
%cmake
%cmake_build

%install
%cmake_install

%oreon_autosplit

%ldconfig_scriptlets

%oreon_files
%doc ChangeLog
%license NOTICE

%oreon_files devel

%changelog
%autochangelog
