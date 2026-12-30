# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 2e0482c4c8578f0b740bff6b849dbe8a0c79e601edbf4f8fe25f2bee58b98ec8
%global source1_hash b9a374f93e888e5d165db8efc91046dcb3bcf9a90cd97abd38fb0e91fe28eb75
%global source2_hash cf625c3db1e65e347f86df457a71e08271462226136c46a9570016811dff3d77
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:            libtdb
Version:         1.4.16
Release:         1%{?dist}
Summary:         The tdb library
License:         LGPL-3.0-or-later
URL:             http://tdb.samba.org/
Source0:        https://www.samba.org/ftp/tdb/tdb-%{version}.tar.gz
Source1:        https://www.samba.org/ftp/tdb/tdb-%{version}.tar.asc
Source2:         tdb.keyring

BuildRequires: oreon-rpm-macros
BuildRequires: make
BuildRequires: clang
BuildRequires: gnupg2
BuildRequires: libxslt
BuildRequires: docbook-style-xsl
BuildRequires: python3-devel

Provides: bundled(libreplace)
Obsoletes: python2-tdb < 1.4.2-1

%description
A library that implements a trivial database.

%package         devel
Summary:         Header files need to link the Tdb library

Requires: libtdb = %{version}-%{release}

%description devel
Header files needed to develop programs that link against the Tdb library.

%package -n tdb-tools
Summary:         Developer tools for the Tdb library

Requires: libtdb = %{version}-%{release}

%description -n tdb-tools
Tools to manage Tdb files

%package -n python3-tdb
Summary: Python3 bindings for the Tdb library
Requires: libtdb = %{version}-%{release}
%{?python_provide:%python_provide python3-tdb}

%description -n python3-tdb
Python3 bindings for libtdb

%prep
%oreon_sha256
echo '%{source1_hash}  %{SOURCE1}' | sha256sum -c -
echo '%{source2_hash}  %{SOURCE2}' | sha256sum -c -
zcat %{SOURCE0} | %oreon_gpgverify --key %{SOURCE2} --sig %{SOURCE1} --data -
%autosetup -n tdb-%{version} -p1

%build
export PYTHONARCHDIR=%{python3_sitearch}
export LDFLAGS="%{build_ldflags} -Wl,--undefined-version"
%configure --disable-rpath \
           --bundled-libraries=NONE \
           --builtin-libraries=replace

%make_build

%check
%make_build check

%install
%make_install
%oreon_autosplit \
  opt:tdb-tools:%{_bindir}/tdbbackup \
  opt:tdb-tools:%{_bindir}/tdbdump \
  opt:tdb-tools:%{_bindir}/tdbtool \
  opt:tdb-tools:%{_bindir}/tdbrestore \
  opt:tdb-tools:%{_mandir}/man8/tdbbackup.8* \
  opt:tdb-tools:%{_mandir}/man8/tdbdump.8* \
  opt:tdb-tools:%{_mandir}/man8/tdbtool.8* \
  opt:tdb-tools:%{_mandir}/man8/tdbrestore.8* \
  opt:python3-tdb:%{python3_sitearch}/__pycache__/_tdb_text.cpython*.py[co] \
  opt:python3-tdb:%{python3_sitearch}/tdb.cpython*.so \
  opt:python3-tdb:%{python3_sitearch}/_tdb_text.py

%oreon_files
%license LICENSE

%oreon_files devel
%doc docs/README

%oreon_files -n tdb-tools

%oreon_files -n python3-tdb

%ldconfig_scriptlets

%changelog
%autochangelog
