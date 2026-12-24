# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 701271b9221eadec0f5f4c99a74a3ef4214123222b757d78d62ef73690f7d8e7
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           container-selinux
Version:        2.251.0
Release:        1%{?dist}
Summary:        SELinux policies for container runtimes
License:        GPL-2.0-only
URL:            https://github.com/containers/container-selinux
BuildArch:      noarch
Source0:        https://github.com/containers/container-selinux/archive/v%{version}/%{name}-%{version}.tar.gz

BuildRequires:  oreon-rpm-macros
BuildRequires:  make
BuildRequires:  selinux-policy-devel

Requires:       selinux-policy
Requires:       policycoreutils

%description
SELinux policy modules for container runtimes including docker,
containerd, and podman.

%prep
%oreon_sha256
%autosetup -p1

%build
%make_build

%install
install -D -p -m 0644 container.pp.bz2 %{buildroot}%{_datadir}/selinux/packages/container.pp.bz2
install -D -p -m 0644 container.if %{buildroot}%{_datadir}/selinux/devel/include/distributed/container.if
install -D -p -m 0644 container_selinux.8 %{buildroot}%{_mandir}/man8/container_selinux.8

%files
%license LICENSE
%doc README.md
%{_datadir}/selinux/packages/container.pp.bz2
%{_datadir}/selinux/devel/include/*/container.if
%{_mandir}/man8/container_selinux.8*

%changelog
%autochangelog
