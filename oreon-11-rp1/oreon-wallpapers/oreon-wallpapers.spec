# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 3a8729399151f07d7d746b9b3189e9e2b21c9dcde42ae096876e8db9669f9659
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           oreon-wallpapers
Version:        11
Release:        2%{?dist}
Summary:        Extra Oreon wallpapers for KDE Plasma

License:        LicenseRef-Oreon
URL:            https://oreonhq.com
Source0:        %{name}-%{version}.tar.xz
BuildArch:      noarch

BuildRequires:  oreon-rpm-macros
BuildRequires:  bash

Requires:       (kimageformats if qt6-qtbase-gui)

%description
Extra Oreon desktop wallpapers for the KDE Plasma wallpaper picker.
These are selectable wallpapers only and do not change the default wallpaper.

%prep
%oreon_sha256
%setup -q

%install
bash ./install-wallpapers.sh %{buildroot} %{_builddir}/%{name}-%{version}/images
%oreon_filelist

%oreon_files
%license COPYING

%changelog
%autochangelog
