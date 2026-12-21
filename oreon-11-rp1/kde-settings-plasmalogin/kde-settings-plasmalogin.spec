# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           kde-settings-plasmalogin
Version:        11
Release:        1%{?dist}
Summary:        Configuration files for Plasma Login Manager
License:        MIT
URL:            https://oreonhq.com/
Source0:        defaults.conf
BuildArch:      noarch

BuildRequires:  oreon-rpm-macros

Requires:       plasma-login-manager
Requires:       oreon-backgrounds

%description
Default configuration for Plasma Login Manager on Oreon.

%install
install -D -m 0644 %{SOURCE0} %{buildroot}%{_prefix}/lib/plasmalogin/defaults.conf
%oreon_filelist

%oreon_files

%changelog
%autochangelog
