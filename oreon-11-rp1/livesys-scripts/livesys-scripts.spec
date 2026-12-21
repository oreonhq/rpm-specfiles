# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash a1c60837b5fdb42e05081c903050ad2e0282f5a4a36b566f12d8d3a7fa8c0469

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           livesys-scripts
Version:        0.9.7
Release:        1%{?dist}
Summary:        Scripts for auto-configuring live media during boot
License:        GPL-3.0-or-later
URL:            https://oreonhq.com
BuildArch:      noarch
Source0:        https://tarballs.oreonhq.com/livesys-scripts-%{version}.tar.gz

BuildRequires:  oreon-rpm-macros
BuildRequires:  systemd-rpm-macros
BuildRequires:  make

%description
Scripts for auto-configuring live media during boot.

%prep
%oreon_sha256
%autosetup -p1

%install
%make_install
mkdir -p %{buildroot}%{_sharedstatedir}/livesys
touch %{buildroot}%{_sharedstatedir}/livesys/livesys-session-extra
touch %{buildroot}%{_sharedstatedir}/livesys/livesys-session-late-extra
%oreon_autosplit \
  skip:%{_sysconfdir}/sysconfig/livesys \
  skip:%{_sharedstatedir}/livesys/livesys-session-extra \
  skip:%{_sharedstatedir}/livesys/livesys-session-late-extra

%preun
%systemd_preun livesys.service livesys-late.service

%post
%systemd_post livesys.service livesys-late.service

%postun
%systemd_postun livesys.service livesys-late.service

%oreon_files
%license COPYING
%doc README.md
%config(noreplace) %{_sysconfdir}/sysconfig/livesys
%dir %{_sharedstatedir}/livesys
%ghost %{_sharedstatedir}/livesys/livesys-session-extra
%ghost %{_sharedstatedir}/livesys/livesys-session-late-extra

%changelog
%autochangelog
