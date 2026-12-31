# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash c5a362ca28e0a35042db1baeadaf9183500b216841e49d72714b80bae50b4445
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

%global debug_package %{nil}

Name:           venus-protocol
Version:        1.1.3
Release:        1%{?dist}
Summary:        Venus Vulkan protocol headers for VirtIO GPU

License:        MIT AND (Apache-2.0 OR MIT)
URL:            https://gitlab.freedesktop.org/virgl/venus-protocol
Source0:        %{url}/-/archive/v%{version}/%{name}-v%{version}.tar.gz
Patch0:         0001-templates-Initialize-ret-before-passing-it-to-vn_siz.patch

BuildArch:      noarch

BuildRequires:  oreon-rpm-macros
BuildRequires:  clang
BuildRequires:  meson >= 0.54.0
BuildRequires:  python3-mako

%description
Venus protocol defines the Vulkan protocol used by the Venus Vulkan driver
for VirtIO GPU.

%package        devel
Summary:        Development files for venus-protocol
Provides:       %{name} = %{version}-%{release}
Provides:       %{name}-static = %{version}-%{release}

%description    devel
Venus protocol defines the Vulkan protocol used by the Venus Vulkan driver
for VirtIO GPU.

%prep
%oreon_sha256
%autosetup -p1 -n %{name}-v%{version}

%build
%meson
%meson_build

%check
%meson_test

%install
%meson_install
mkdir -p %{buildroot}%{_datadir}/pkgconfig
mv %{buildroot}%{_libdir}/pkgconfig/%{name}.pc %{buildroot}%{_datadir}/pkgconfig/

%files devel
%doc README
%{_includedir}/%{name}/
%{_datadir}/pkgconfig/%{name}.pc

%changelog
%autochangelog
