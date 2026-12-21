# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 0e85c8702248b8dd64144f594147553650cdd0e4c951690345faace79c217c4d

Name: bubblewrap
Version: 0.13.1
Release: 1%{?dist}
Summary: Unprivileged sandboxing tool
License: LGPL-2.1-or-later
URL: https://github.com/containers/bubblewrap
Source0: https://github.com/containers/bubblewrap/releases/download/v%{version}/bubblewrap-%{version}.tar.xz

BuildRequires: oreon-rpm-macros
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: gcc
BuildRequires: pkgconfig
BuildRequires: pkgconfig(libcap)
BuildRequires: pkgconfig(libselinux)
BuildRequires: docbook-style-xsl
BuildRequires: libxslt
BuildRequires: bash-completion

%description
bubblewrap creates restricted unprivileged environments for running programs.

%prep
%oreon_sha256
%autosetup -n bubblewrap-%{version} -p1

%build
%meson
%meson_build

%install
%meson_install

%check
%meson_test --exclude test-run.sh

%files
%license COPYING COPYING.LIB
%doc README.md
%{_bindir}/bwrap
%{_mandir}/man1/bwrap.1*
%{_datadir}/bash-completion/completions/bwrap
%{_datadir}/zsh/site-functions/_bwrap

%changelog
%autochangelog
