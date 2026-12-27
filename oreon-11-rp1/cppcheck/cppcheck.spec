# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 1d28cafa6605cb3cab438ba5f0437148ffc08686aa171fb662b7e1875f682618
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

%global with_rules 1

Name:           cppcheck
Version:        2.23.1
Release:        1%{?dist}
Summary:        Tool for static C/C++ code analysis
License:        GPL-3.0-or-later
URL:            http://cppcheck.sourceforge.io/
Source0:        https://github.com/danmar/%{name}/archive/%{version}/%{name}-%{version}.tar.gz

Patch0:         cppcheck-2.11-translations.patch

BuildRequires: oreon-rpm-macros
BuildRequires:  clang
BuildRequires:  docbook-style-xsl
BuildRequires:  libxslt
BuildRequires:  cmake
BuildRequires:  desktop-file-utils
BuildRequires:  pcre-devel
BuildRequires:  tinyxml2-devel >= 2.1.0
BuildRequires:  zlib-devel
BuildRequires:  python3-devel
BuildRequires:  python3-setuptools
BuildRequires:  qt6-qtbase-devel
BuildRequires:  qt6-qttools-devel
BuildRequires:  qt6-linguist
BuildRequires:  make
BuildRequires:  boost-devel
BuildRequires:  ninja-build

%description
Cppcheck is a static analysis tool for C/C++ code. Unlike C/C++
compilers and many other analysis tools it does not detect syntax
errors in the code. Cppcheck primarily detects the types of bugs that
the compilers normally do not detect. The goal is to detect only real
errors in the code (i.e. have zero false positives).

%package gui
Summary:        Graphical user interface for cppcheck
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description gui
This package contains the graphical user interface for cppcheck.

%package htmlreport
Summary:        HTML reporting for cppcheck
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       python3-pygments

%description htmlreport
This package contains the Python utility for generating html reports
from xml files first generated using cppcheck.

%prep
%oreon_sha256
%setup -q
%patch -P 0 -p1 -b .translations
rm -r externals/tinyxml2
cd gui/help
$(qmake6 -query QT_HOST_LIBEXECS)/qhelpgenerator online-help.qhcp -o online-help.qhc

%build
make DB2MAN=/usr/share/sgml/docbook/xsl-stylesheets/manpages/docbook.xsl man

%cmake \
  -DCMAKE_BUILD_TYPE=Release \
  -DUSE_MATCHCOMPILER=ON \
%if %{with_rules}
  -DHAVE_RULES=yes \
%else
  -DHAVE_RULES=no \
%endif
  -DBUILD_GUI=1 \
  -DUSE_QT6=1 \
  -DBUILD_SHARED_LIBS:BOOL=OFF \
  -DBUILD_TESTS=yes \
  -DFILESDIR=%{_datadir}/Cppcheck \
  -DUSE_BUNDLED_TINYXML2=OFF \
  -DENABLE_OSS_FUZZ=OFF \
  -DUSE_BOOST=1
%cmake_build

%install
%cmake_install
install -D -p -m 644 cppcheck.1 %{buildroot}%{_mandir}/man1/cppcheck.1
desktop-file-validate %{buildroot}%{_datadir}/applications/cppcheck-gui.desktop
install -D -p -m 644 gui/cppcheck-gui.png %{buildroot}%{_datadir}/pixmaps/cppcheck-gui.png
install -D -p -m 644 gui/help/online-help.qhc %{buildroot}%{_datadir}/Cppcheck/help/online-help.qhc
install -D -p -m 644 gui/help/online-help.qch %{buildroot}%{_datadir}/Cppcheck/help/online-help.qch
install -D -p -m 755 reports/htmlreport/cppcheck-htmlreport %{buildroot}%{_bindir}/cppcheck-htmlreport
grep -l "#\!/usr/bin/env python3" %{buildroot}%{_datadir}/Cppcheck/addons/*.py | xargs chmod +x
%oreon_autosplit \
  nodevel \
  opt:gui:%{_bindir}/cppcheck-gui \
  opt:gui:%{_datadir}/applications/cppcheck-gui.desktop \
  opt:gui:%{_datadir}/pixmaps/cppcheck-gui.png \
  opt:gui:%{_datadir}/icons/hicolor/64x64/apps/cppcheck-gui.png \
  opt:gui:%{_datadir}/icons/hicolor/scalable/apps/cppcheck-gui.svg \
  opt:htmlreport:%{_bindir}/cppcheck-htmlreport

%check
%ctest --parallel 1 -E addon

%oreon_files
%doc AUTHORS man/manual.md man/reference-cfg-format.md
%license COPYING

%oreon_files gui

%oreon_files htmlreport

%changelog
%autochangelog
