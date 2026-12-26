# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash baf58449f6e89d19f475899ad5fb9196fdc46c03cc53233f4e39cf2978f9cff7

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           spice-protocol
Version:        0.14.5
Release:        1%{?dist}
Summary:        Spice protocol header files
License:        BSD-3-Clause
URL:            https://www.spice-space.org/
Source0:        https://www.spice-space.org/download/releases/%{name}-%{version}.tar.xz
BuildArch:      noarch

BuildRequires:  oreon-rpm-macros
BuildRequires:  meson

%description
Header files describing the SPICE protocol.

%prep
%oreon_sha256
%autosetup -p1

%build
%meson
%meson_build

%install
%meson_install
%oreon_filelist

%oreon_files
%license COPYING

%changelog
%autochangelog
