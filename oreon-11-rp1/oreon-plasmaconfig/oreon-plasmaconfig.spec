# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 1254afc5992e4557301ccc034c5cbdf0acc377fbbb7874167e923194528878d1
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           oreon-plasmaconfig
Version:        11
Release:        3%{?dist}
Summary:        Oreon Plasma look-and-feel package

License:        GPL-2.0-or-later
URL:            https://oreonhq.com/
Source0:        %{name}-%{version}.tar.gz
Source1:        kdeglobals
BuildArch:      noarch

BuildRequires:  oreon-rpm-macros

Requires:       plasma-workspace

%description
Oreon look-and-feel package for KDE Plasma.

%prep
%oreon_sha256
%setup -q

%install
mkdir -p %{buildroot}%{_datadir}/plasma/look-and-feel
cp -a org.oreonproject.oreon.desktop %{buildroot}%{_datadir}/plasma/look-and-feel/
install -D -m 0644 %{SOURCE1} %{buildroot}%{_sysconfdir}/xdg/kdeglobals
%oreon_autosplit skip:%{_sysconfdir}/xdg/kdeglobals

%oreon_files
%config(noreplace) %{_sysconfdir}/xdg/kdeglobals

%changelog
%autochangelog
