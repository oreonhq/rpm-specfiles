# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Summary:        Oreon package repositories
Name:           oreon-repos
Version:        11
Release:        4%{?dist}
License:        MIT
URL:            https://oreonhq.com/

Provides:       oreon-repos(%{version}) = %{release}
Requires:       system-release >= %{version}
Requires:       oreon-gpg-keys >= %{version}-%{release}
BuildArch:      noarch

BuildRequires:  oreon-rpm-macros

Source1:        oreon.repo
Source10:       RPM-GPG-KEY-oreon-11-primary

%description
Oreon package repository configuration and GPG keys.

%package -n oreon-gpg-keys
Summary:        Oreon RPM GPG keys
Requires:       filesystem

%description -n oreon-gpg-keys
GPG keys for Oreon 11 package verification.

%install
install -d -m 755 %{buildroot}%{_sysconfdir}/pki/rpm-gpg
install -m 644 %{SOURCE10} %{buildroot}%{_sysconfdir}/pki/rpm-gpg/

pushd %{buildroot}%{_sysconfdir}/pki/rpm-gpg/
ln -s RPM-GPG-KEY-oreon-11-primary RPM-GPG-KEY-oreon-11-x86_64
ln -s RPM-GPG-KEY-oreon-11-primary RPM-GPG-KEY-oreon-11-noarch
popd

install -d -m 755 %{buildroot}%{_sysconfdir}/yum.repos.d
install -m 644 %{SOURCE1} %{buildroot}%{_sysconfdir}/yum.repos.d/oreon.repo

%oreon_autosplit   skip:%{_sysconfdir}/yum.repos.d/oreon.repo   oreon-gpg-keys:%{_sysconfdir}/pki/rpm-gpg

%oreon_files
%dir %{_sysconfdir}/yum.repos.d
%config(noreplace) %{_sysconfdir}/yum.repos.d/oreon.repo

%oreon_files -n oreon-gpg-keys
%dir %{_sysconfdir}/pki/rpm-gpg

%changelog
%autochangelog
