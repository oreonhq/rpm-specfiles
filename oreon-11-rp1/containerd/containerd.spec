# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 2b0627201f26aae996f7b38497be1b1468b15f686a1222be3fd9f6cf1e7fe4f0
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name:           containerd
Version:        2.4.4
Release:        2%{?dist}
Summary:        An industry-standard container runtime
License:        Apache-2.0
URL:            https://containerd.io/
Source0:        https://github.com/containerd/containerd/archive/v%{version}/%{name}-%{version}.tar.gz

BuildRequires:  oreon-rpm-macros
BuildRequires:  golang
BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  systemd-rpm-macros

Requires:       runc

%description
containerd is an industry-standard container runtime with an emphasis on
simplicity, robustness, and portability.

%prep
%oreon_sha256
%autosetup -p1

%build
GOFLAGS="-mod=vendor" %make_build

%install
%make_install PREFIX=%{_prefix}
install -D -p -m 0644 containerd.service %{buildroot}%{_unitdir}/containerd.service
sed -i 's|/usr/local/bin/containerd|%{_bindir}/containerd|g' %{buildroot}%{_unitdir}/containerd.service
%oreon_autosplit nodevel

%post
%systemd_post containerd.service

%preun
%systemd_preun containerd.service

%postun
%systemd_postun_with_restart containerd.service

%oreon_files
%license LICENSE
%doc README.md

%changelog
%autochangelog
