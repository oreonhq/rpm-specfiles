# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 6b6d47ab0f35fe1c09bda0c62821c8d97a0cbe7f6e9404b338df7bde0182c4f4
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           policycoreutils
Version:        3.11
Release:        1%{?dist}
Summary:        SELinux policy core utilities
License:        GPL-2.0-or-later
URL:            https://github.com/SELinuxProject/selinux
Source0:        %{url}/releases/download/%{version}/selinux-%{version}.tar.gz

BuildRequires:  oreon-rpm-macros
BuildRequires:  clang
BuildRequires:  make
BuildRequires:  gettext
BuildRequires:  pam-devel
BuildRequires:  audit-libs-devel
BuildRequires:  libcap-ng-devel
BuildRequires:  libselinux-devel >= %{version}
BuildRequires:  libsemanage-devel >= %{version}
BuildRequires:  libsepol-devel >= %{version}
BuildRequires:  libsepol-static >= %{version}

Requires:       libselinux-utils >= %{version}
Requires:       libsepol >= %{version}
Provides:       /sbin/fixfiles
Provides:       /sbin/restorecon

%description
Security-enhanced Linux is a feature of the Linux kernel and a number of
utilities with enhanced security functionality designed to add mandatory access
controls to Linux. policycoreutils contains the policy core utilities that are
required for basic operation of a SELinux system. These utilities include
load_policy to load policies, setfiles to label filesystems and newrole to
switch roles.

%prep
%oreon_sha256
%autosetup -n selinux-%{version} -p1

%build
%make_build -C policycoreutils \
    SBINDIR=%{_sbindir} \
    LSPP_PRIV=y \
    LIBDIR=%{_libdir} \
    SEMODULE_PATH=/usr/sbin \
    LIBSEPOLA=%{_libdir}/libsepol.a \
    all

%install
%make_install -C policycoreutils \
    SBINDIR=%{_sbindir} \
    LSPP_PRIV=y \
    LIBDIR=%{_libdir} \
    SEMODULE_PATH=/usr/sbin \
    LIBSEPOLA=%{_libdir}/libsepol.a
chmod 0755 %{buildroot}%{_bindir}/newrole
rm -f %{buildroot}%{_sbindir}/open_init_pty
rm -f %{buildroot}%{_sbindir}/run_init
rm -f %{buildroot}%{_mandir}/man8/open_init_pty.8*
rm -f %{buildroot}%{_mandir}/man8/run_init.8*
rm -f %{buildroot}%{_mandir}/ru/man8/run_init.8*
rm -f %{buildroot}%{_mandir}/ru/man8/open_init_pty.8*
rm -rf %{buildroot}%{_sysconfdir}/rc.d/init.d
%oreon_autosplit

%oreon_files
%license policycoreutils/LICENSE
%doc README.md

%changelog
%autochangelog
