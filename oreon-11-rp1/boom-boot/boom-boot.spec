# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash a80efc4ad3309ba0ff1285d26b1d232853756d0b1a8fdb4ab9e2c8a29bf38333

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           boom-boot
Version:        1.6.9
Release:        1%{?dist}
Summary:        Libraries and tools for managing BootLoader Specification entries
License:        Apache-2.0
URL:            https://github.com/snapshotmanager/boom-boot
BuildArch:      noarch
Source0:        https://github.com/snapshotmanager/boom-boot/archive/refs/tags/%{version}.tar.gz#/boom-boot-%{version}.tar.gz

BuildRequires:  oreon-rpm-macros
BuildRequires:  make
BuildRequires:  python3-devel
BuildRequires:  python3-build
BuildRequires:  python3-installer
BuildRequires:  python3-setuptools
BuildRequires:  python3-wheel
BuildRequires:  python3-pip
BuildRequires:  python3-dbus

Requires:       python3-boom = %{version}-%{release}
Requires:       %{name}-conf = %{version}-%{release}
Requires:       python3-dbus
Requires:       systemd >= 254

%description
Boom is a boot manager for Linux systems using boot loaders that support
the BootLoader Specification for boot entry configuration.

%package -n python3-boom
Summary:        Python 3 library for managing BootLoader Specification entries
Requires:       python3
Recommends:     lvm2
Recommends:     %{name}-conf = %{version}-%{release}

%description -n python3-boom
Python 3 library for creating and managing BootLoader Specification entries.

%package conf
Summary:        Configuration files for %{name}

%description conf
Configuration files and directories for %{name}.

%prep
%oreon_sha256
%autosetup -p1 -n %{name}-%{version}

%build
%oreon_py_build

%install
%oreon_py_install
install -d -m 700 %{buildroot}/boot/boom/profiles
install -d -m 700 %{buildroot}/boot/boom/hosts
install -d -m 700 %{buildroot}/boot/loader/entries
install -d -m 700 %{buildroot}/boot/boom/cache
install -m 644 examples/boom.conf %{buildroot}/boot/boom/boom.conf
install -D -m 644 man/man8/boom.8 %{buildroot}%{_mandir}/man8/boom.8
install -D -m 644 man/man5/boom.5 %{buildroot}%{_mandir}/man5/boom.5
%oreon_autosplit \
  'python3-boom:%{python3_sitelib}/boom*' \
  skip:/boot/boom/boom.conf

%oreon_files
%license LICENSE
%doc README.md

%oreon_files -n python3-boom
%license LICENSE

%files conf
%license LICENSE
%dir /boot/boom
%config(noreplace) /boot/boom/boom.conf
%dir /boot/boom/profiles
%dir /boot/boom/hosts
%dir /boot/boom/cache
%dir /boot/loader/entries

%changelog
%autochangelog
