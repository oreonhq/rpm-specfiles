# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global commit 4ed41c21e3857f96ab935b45092bbb07c3ccd5be
%global source0_hash 82eb6b28236988bf7b64863ed8698e9204ff99610c73775aa3d67b1a63aab33e

Name: vpnc-scripts
Version: 0
Release: 1%{?dist}
Summary: Network configuration scripts for VPN clients
License: GPL-2.0-or-later
URL: https://gitlab.com/openconnect/vpnc-scripts
Source0: https://gitlab.com/openconnect/vpnc-scripts/-/archive/%{commit}/vpnc-scripts-%{commit}.tar.bz2
BuildArch: noarch

BuildRequires: oreon-rpm-macros

Requires: iproute
Requires: iputils

%description
vpnc-scripts configures routing and name resolution for OpenConnect and
compatible VPN clients.

%prep
%oreon_sha256
%autosetup -n vpnc-scripts-%{commit} -p1

%build

%install
install -Dpm0755 vpnc-script %{buildroot}%{_prefix}/lib/vpnc-script
install -Dpm0755 vpnc-script-ptrtd %{buildroot}%{_prefix}/lib/vpnc-script-ptrtd
install -Dpm0755 vpnc-script-sshd %{buildroot}%{_prefix}/lib/vpnc-script-sshd

%files
%license COPYING
%{_prefix}/lib/vpnc-script
%{_prefix}/lib/vpnc-script-ptrtd
%{_prefix}/lib/vpnc-script-sshd

%changelog
%autochangelog
