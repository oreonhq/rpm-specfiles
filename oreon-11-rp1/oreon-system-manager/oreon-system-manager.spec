# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 11e774a914d56c4002e2cbed511e20a6a6882ef9644bc2a3e78bab9d764ba720
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           oreon-system-manager
Version:        1.0.5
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
rm -f %{buildroot}%{_datadir}/icons/hicolor/200x200/apps/oreon-system-manager.png
for size in 16 22 24 32 48 64 128 256 512; do
  install -Dm644 assets/icons/oreon-system-manager-${size}.png \
    %{buildroot}%{_datadir}/icons/hicolor/${size}x${size}/apps/oreon-system-manager.png
done
%oreon_filelist

%oreon_files
%license LICENSE
%doc README.md

%changelog
%autochangelog
