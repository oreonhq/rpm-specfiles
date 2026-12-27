# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash ffe5eff04c26fba4f710942635a4e520f9000c96cf1ad0c7cab16a516d93c852
%global source1_hash 73ffff0a56477a06aec400d3f135b909d48a61e1f39eb1d23ceca9296cfaf2b2
%global source2_hash ed9f4581a67da5504487610acc1ceae1c8a934f90d900d65bb94f6e54e6a60f0
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

%global talloc_version 2.5.0

Name:           libtevent
Version:        0.17.4
Release:        1%{?dist}
Summary:        The tevent library
License:        LGPL-3.0-or-later
URL:            http://tevent.samba.org/
Source0:        https://www.samba.org/ftp/tevent/tevent-%{version}.tar.gz
Source1:        https://www.samba.org/ftp/tevent/tevent-%{version}.tar.asc
Source2:        tevent.keyring

BuildRequires: oreon-rpm-macros
BuildRequires: docbook-style-xsl
BuildRequires: doxygen
BuildRequires: clang
BuildRequires: gnupg2
BuildRequires: cmocka-devel >= 1.1.3
BuildRequires: libtalloc-devel >= %{talloc_version}
BuildRequires: libxslt
BuildRequires: make
BuildRequires: python3-devel
BuildRequires: python3-talloc-devel >= %{talloc_version}

Provides: bundled(libreplace)
Obsoletes: python2-tevent < 0.10.0-1

%description
Tevent is an event system based on the talloc memory management library.
Tevent has support for many event types, including timers, signals, and
the classic file descriptor events.
Tevent also provide helpers to deal with asynchronous code providing the
tevent_req (Tevent Request) functions.

%package devel
Summary:        Developer tools for the Tevent library

Requires: libtevent%{?_isa} = %{version}-%{release}
Requires: libtalloc-devel%{?_isa} >= %{talloc_version}

%description devel
Header files needed to develop programs that link against the Tevent library.

%package -n python3-tevent
Summary:        Python 3 bindings for the Tevent library

Requires: libtevent%{?_isa} = %{version}-%{release}
%{?python_provide:%python_provide python3-tevent}

%description -n python3-tevent
Python 3 bindings for libtevent

%prep
%oreon_sha256
echo '%{source1_hash}  %{SOURCE1}' | sha256sum -c -
echo '%{source2_hash}  %{SOURCE2}' | sha256sum -c -
gzip -dc %{SOURCE0} > tevent-%{version}.tar
%{gpgverify} --keyring='%{SOURCE2}' --signature='%{SOURCE1}' --data='tevent-%{version}.tar'
rm -f tevent-%{version}.tar
%autosetup -n tevent-%{version} -p1

%build
export PYTHONARCHDIR=%{python3_sitearch}
%configure --disable-rpath \
           --bundled-libraries=NONE \
           --builtin-libraries=replace

%make_build

doxygen doxy.config

%check
%make_build check

%install
%make_install

rm -f doc/man/man3/todo*
install -d -m0755 %{buildroot}%{_mandir}
cp -a doc/man/man3 %{buildroot}%{_mandir}
%oreon_autosplit \
  opt:python3-tevent:%{python3_sitearch}/tevent.py \
  opt:python3-tevent:%{python3_sitearch}/__pycache__/tevent.* \
  opt:python3-tevent:%{python3_sitearch}/_tevent.cpython*.so \
  opt:devel:%{_mandir}/man3/tevent*

%oreon_files
%license LICENSE

%oreon_files devel

%oreon_files -n python3-tevent

%ldconfig_scriptlets

%changelog
%autochangelog
