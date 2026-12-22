# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 839cfb5931e3f325efc9ae906d1760f8a3f49ba8e7d31f06e0c5b1d7e6e5137c
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           oreon-system-manager
Version:        1.0.4
Release:        1%{?dist}
Summary:        Qt6 system manager for Oreon packages, repos, containers, and drivers
License:        GPL-3.0-or-later
URL:            https://oreonhq.com
Source0:        https://tarballs.oreonhq.com/%{name}-%{version}.tar.gz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake >= 3.16
BuildRequires:  ninja-build
BuildRequires:  gcc-c++
BuildRequires:  qt6-qtbase-devel
BuildRequires:  qt6-qtsvg-devel

Requires:       qt6-qtbase%{?_isa}
Requires:       qt6-qtbase-gui%{?_isa}
Requires:       qt6-qtsvg%{?_isa}
Requires:       polkit
Requires:       dnf
Requires:       breeze
Recommends:     flatpak

%description
Manage DNF packages and repositories, Docker and Distrobox containers, Flatpak,
and hardware driver suggestions with a Qt6 GUI.

%prep
%oreon_sha256
%autosetup -n %{name}-%{version}

%build
%cmake -DCMAKE_BUILD_TYPE=Release
%cmake_build

%install
%cmake_install
%oreon_filelist

%oreon_files
%license LICENSE
%doc README.md

%changelog
%autochangelog
