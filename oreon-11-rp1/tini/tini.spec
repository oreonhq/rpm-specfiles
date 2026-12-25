# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 0fd35a7030052acd9f58948d1d900fe1e432ee37103c5561554408bdac6bbf0d
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           tini
Version:        0.19.0
Release:        1%{?dist}
Summary:        A tiny but valid init for containers
License:        MIT
URL:            https://github.com/krallin/tini
Source0:        https://github.com/krallin/tini/archive/v%{version}/%{name}-%{version}.tar.gz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  gcc
BuildRequires:  glibc-static

%description
tini is a tiny init for containers that spawns a single child process
and waits for it to exit while reaping zombies and forwarding signals.

%prep
%oreon_sha256
%autosetup -p1
sed -i 's/-Wl,-s//g' CMakeLists.txt

%build
%cmake -DCMAKE_BUILD_TYPE=Release -DCMAKE_POLICY_VERSION_MINIMUM=3.5 -DCMAKE_C_FLAGS="%{optflags} -Wno-error=strict-prototypes"
%cmake_build

%install
%cmake_install
ln -s tini %{buildroot}%{_bindir}/docker-init

%files
%license LICENSE
%doc README.md
%{_bindir}/tini
%{_bindir}/tini-static
%{_bindir}/docker-init

%changelog
%autochangelog
