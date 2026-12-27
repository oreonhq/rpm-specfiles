# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash a59cc3331e2eb903ec36933ad52a45888041cac31e44f553a00511131242c483

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name: libfyaml
Version: 0.9.6
Release: 1%{?dist}
Summary: Complete YAML parser and emitter
License: MIT AND GPL-2.0-only AND BSD-2-Clause
URL: https://github.com/pantoniou/libfyaml
Source0: %{url}/releases/download/v%{version}/%{name}-%{version}.tar.gz
Source1: LICENSE-GPL-2.0
Source2: LICENSE-BSD-2-Clause
Patch0: libfyaml-0.9.6-version-and-tests.patch

BuildRequires: oreon-rpm-macros
BuildRequires: libtool
BuildRequires: libyaml-devel
BuildRequires: make
BuildRequires: pkgconfig(check)

Provides: bundled(libxxhash)

%description
A fancy 1.2 YAML and JSON parser/writer.

Fully feature complete YAML parser and emitter, supporting
the latest YAML spec and passing the full YAML testsuite.

It is designed to be very efficient, avoiding copies of data,
and has no artificial limits like the 1024 character limit for
implicit keys.

%package -n fyaml-utils
Summary: Utility tools for libfyaml
Requires: %{name}%{?_isa} = %{version}-%{release}

%description -n fyaml-utils
Utility tools for libfyaml.

%package devel
Summary: Development files for libfyaml
Requires: %{name}%{?_isa} = %{version}-%{release}
Provides: pkgconfig(libfyaml) = %{version}

%description devel
Header files and libraries for libfyaml.

%prep
%oreon_sha256
%autosetup -p1
cp %{SOURCE1} .
cp %{SOURCE2} .

%build
%configure --disable-network
sed -i -e 's! -shared ! -Wl,--as-needed\0!g' libtool
%make_build

%install
%make_install
find %{buildroot} -name '*.la' -delete
rm -f %{buildroot}%{_libdir}/libfyaml.a
%oreon_autosplit \
  opt:fyaml-utils:%{_bindir}/fy-compose \
  opt:fyaml-utils:%{_bindir}/fy-dump \
  opt:fyaml-utils:%{_bindir}/fy-filter \
  opt:fyaml-utils:%{_bindir}/fy-join \
  opt:fyaml-utils:%{_bindir}/fy-testsuite \
  opt:fyaml-utils:%{_bindir}/fy-tool \
  opt:fyaml-utils:%{_bindir}/fy-ypath \
  opt:fyaml-utils:%{_mandir}/man1/fy-compose.1* \
  opt:fyaml-utils:%{_mandir}/man1/fy-dump.1* \
  opt:fyaml-utils:%{_mandir}/man1/fy-filter.1* \
  opt:fyaml-utils:%{_mandir}/man1/fy-join.1* \
  opt:fyaml-utils:%{_mandir}/man1/fy-testsuite.1* \
  opt:fyaml-utils:%{_mandir}/man1/fy-tool.1* \
  opt:fyaml-utils:%{_mandir}/man1/fy-ypath.1* \
  opt:devel:%{_mandir}/man3/libfyaml*.3*

%check
make check

%oreon_files
%license LICENSE
%license LICENSE-GPL-2.0
%license LICENSE-BSD-2-Clause
%doc README.md
%doc AUTHORS

%oreon_files -n fyaml-utils

%oreon_files devel

%changelog
%autochangelog
