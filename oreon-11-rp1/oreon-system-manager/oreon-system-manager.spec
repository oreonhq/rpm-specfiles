# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global commit 7e59e8467ef94c2781617b8aa587d650aaabbd87
%global source0_hash 6f2aff3232400b5603e4f11b3701591c8550d522f954511c7186929ba2464099
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           oreon-system-manager
Version:        1.0.3
Release:        1%{?dist}
Summary:        Qt6 system manager for Oreon packages, repos, containers, and drivers
License:        GPL-3.0-or-later
URL:            https://oreonhq.com
Source0:        https://git.oreonhq.com/oreonhq/%{name}/archive/%{commit}.tar.gz#/%{name}-%{commit}.tar.gz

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
%autosetup -n %{name}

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
