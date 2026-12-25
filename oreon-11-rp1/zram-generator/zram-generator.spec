# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 9c82cd3db386e82fba2adfe01c3d09436c9e9cfe3ca8bb341d7eb882768c58af
%global source1_hash 5e22a75057fba86229c60bf3374625396fad446f941f884d176021e44f775ccf
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name:           zram-generator
Version:        1.2.1
Release:        1%{?dist}
Summary:        Systemd unit generator for zram swap devices
License:        MIT
URL:            https://github.com/systemd/zram-generator
Source0:        https://github.com/systemd/zram-generator/archive/v%{version}/%{name}-%{version}.tar.gz
Source1:        zram-generator.conf
Source2:        %{name}-%{version}-vendor.tar.xz
Source3:        Cargo.lock

BuildRequires:  oreon-rpm-macros
BuildRequires:  cargo
BuildRequires:  rustc
BuildRequires:  gcc
BuildRequires:  glibc-devel
BuildRequires:  systemd-rpm-macros

Requires:       systemd

%description
This is a systemd unit generator that enables swap on zram.
With zram, there is no physical swap device. Part of the available RAM
holds compressed pages instead.

%package defaults
Summary:        Default configuration for %{name}
BuildArch:      noarch
Requires:       %{name} = %{version}-%{release}
Provides:       zram-generator-defaults = %{version}-%{release}

%description defaults
Default zram-generator configuration enabling compressed swap on zram0.

%prep
%oreon_sha256
echo '%{source1_hash}  %{SOURCE2}' | sha256sum -c -
%autosetup -p1
tar -xf %{SOURCE2}
cp -p %{SOURCE3} Cargo.lock

%build
export SYSTEMD_UTIL_DIR=%{_prefix}/lib/systemd
%oreon_cargo_prep vendor
%oreon_cargo_build

%install
install -D -p -m 0755 target/release/zram-generator \
    %{buildroot}%{_systemdgeneratordir}/zram-generator
install -D -p -m 0644 %{SOURCE1} \
    %{buildroot}%{_prefix}/lib/systemd/zram-generator.conf
install -d -m 0755 %{buildroot}%{_sysconfdir}/systemd/zram-generator.conf.d

%check
export SYSTEMD_UTIL_DIR=%{_prefix}/lib/systemd
%oreon_cargo_test

%files
%license LICENSE
%doc README.md
%{_systemdgeneratordir}/zram-generator
%dir %{_sysconfdir}/systemd/zram-generator.conf.d

%files defaults
%{_prefix}/lib/systemd/zram-generator.conf

%changelog
%autochangelog
