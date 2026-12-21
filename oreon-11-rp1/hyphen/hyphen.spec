# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash a51c876e588108695e88450310d9b3ea9d94d30bcd455c9a2bad2ffed09c1160
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: hyphen
Version: 2.8.10
Release: 1%{?dist}
Summary: Hyphenation library using TeX hyphenation patterns
License: GPL-2.0-only OR LGPL-2.1-or-later OR MPL-1.1
URL: https://github.com/hunspell/hyphen
Source0: https://github.com/hunspell/hyphen/releases/download/v2.8.10/hyphen-2.8.10.tar.gz

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: make
BuildRequires: patchelf
BuildRequires: perl-interpreter
BuildRequires: make
%endif

%description
Hyphen is a hyphenation library that uses converted TeX hyphenation patterns. It is used by LibreOffice, WebKit and other applications.

%package devel
Summary: Development files for hyphen
Requires: hyphen%{?_isa} = %{version}-%{release}

%description devel
The hyphen-devel package contains libraries and header files for
developing applications that use hyphen.

%prep
%oreon_sha256
%autosetup -p1

%build
%oreon_configure \
  --disable-static
%oreon_make

%install
%oreon_make_install
rm -f %{buildroot}%{_libdir}/*.la
find %{buildroot} -type f | while read -r f; do
  file -b "$f" | grep -q '^ELF' || continue
  r=$(patchelf --print-rpath "$f")
  if [ -n "$r" ]; then
    chmod u+w "$f"
    patchelf --remove-rpath "$f"
  fi
done
pushd %{buildroot}%{_datadir}/hyphen/
for lang in en_AG en_AU en_BS en_BW en_BZ en_CA en_DK en_GB en_GH en_HK en_IE en_IN en_JM en_MW en_NA en_NZ en_PH en_SG en_TT en_ZA en_ZM en_ZW; do
  ln -s hyph_en_US.dic hyph_$lang.dic
done
popd
%oreon_filelist_devel

%files -f %{_builddir}/%{name}.files
%license COPYING COPYING.LGPL COPYING.MPL
%doc AUTHORS ChangeLog README README.hyphen README.nonstandard TODO

%files devel -f %{_builddir}/%{name}-devel.files
