# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash d6e8e6424c544cdab9b51cae320c3a9aa5590e8e1ffbd1f862eb395fd8c5bc28
%global source1_hash bbc3cd9738f84a3357a621bd532f82018929119abefd9c311c7ff9cba725a553
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name:           containerd
Version:        2.2.2
Release:        1%{?dist}
Summary:        An industry-standard container runtime
License:        Apache-2.0
URL:            https://containerd.io/
Source0:        https://github.com/containerd/containerd/archive/v%{version}/%{name}-%{version}.tar.gz
Source1:        %{name}-%{version}-vendor.tar.xz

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
echo '%{source1_hash}  %{SOURCE1}' | sha256sum -c -
%autosetup -p1
tar -xf %{SOURCE1}

%build
GOFLAGS="-mod=vendor" %make_build

%install
%make_install PREFIX=%{buildroot}%{_prefix}
install -D -p -m 0644 containerd.service %{buildroot}%{_unitdir}/containerd.service

%post
%systemd_post containerd.service

%preun
%systemd_preun containerd.service

%postun
%systemd_postun_with_restart containerd.service

%files
%license LICENSE
%doc README.md
%{_bindir}/containerd*
%{_bindir}/ctr
%{_unitdir}/containerd.service

%changelog
%autochangelog
