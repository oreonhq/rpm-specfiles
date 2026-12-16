# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash cbc35996e911144fa62925366ad6a6212d6af2588f1e39075954973bbee627ae

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           ebook-tools
Version:        0.2.2
Release:        1%{?dist}
Summary:        Tools and library for accessing EPUB files
License:        MIT
URL:            https://sourceforge.net/projects/ebook-tools
Source0:        https://downloads.sourceforge.net/ebook-tools/ebook-tools-%{version}.tar.gz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc
BuildRequires:  pkgconf
BuildRequires:  pkgconfig(libxml-2.0)
BuildRequires:  pkgconfig(libzip)

%description
A library and tools for accessing and converting ebook files, including EPUB.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description devel
Headers for the epub library from ebook-tools.

%prep
%oreon_sha256
%autosetup -p1

%build
%cmake -DCMAKE_POLICY_VERSION_MINIMUM=3.5
%cmake_build

%install
%cmake_install

%ldconfig_scriptlets

%files
%license LICENSE
%doc README
%{_bindir}/einfo
%{_bindir}/lit2epub
%{_libdir}/libepub.so.0*

%files devel
%{_includedir}/epub.h
%{_includedir}/epub_shared.h
%{_includedir}/epub_version.h
%{_libdir}/libepub.so

%changelog
%autochangelog
