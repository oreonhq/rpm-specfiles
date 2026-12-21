# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 188a8a5de2ad2099a2e97e42f34721bfc4c16c8d33808de0f7484f99d714a3df
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: libnfs
Version: 7.0.2
Release: 1%{?dist}
Summary: Client library for accessing NFS shares over a network
License: LGPL-2.1-or-later AND BSD-2-Clause
URL: https://github.com/sahlberg/libnfs
Source0: https://github.com/sahlberg/libnfs/archive/libnfs-7.0.2/libnfs-7.0.2.tar.gz

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: make
BuildRequires: patchelf
BuildRequires: autoconf
BuildRequires: automake
BuildRequires: libtool
BuildRequires: gnutls-devel
BuildRequires: krb5-devel
%endif

%description
LibNFS is a client library for accessing NFS shares over a network.
LibNFS is a pure async library with a sync wrapper.

%package devel
Summary: Development files for %{name}
Requires: %{name}%{?_isa} = %{version}-%{release}

%description devel
The %{name}-devel package contains libraries and header files for
developing applications that use %{name}.

%package utils
Summary: Utilities for accessing NFS servers
License: GPL-3.0-or-later
Requires: libnfs%{?_isa} = %{version}-%{release}

%description utils
The libnfs-utils package contains simple client programs for accessing
NFS servers using libnfs.

%prep
%oreon_sha256
%autosetup -n libnfs-libnfs-%{version} -p1

%build
autoreconf -vif
%oreon_configure \
  --disable-static \
  --disable-examples \
  --disable-werror \
  --enable-pthread
%oreon_make V=1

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
%oreon_filelist_devel
python3 - %{_builddir}/%{name} << 'PY'
import sys
from pathlib import Path
base = sys.argv[1]
rules = [
    ('utils', ('/bin/nfs-', '/man1/nfs-')),
]
moved = {name: [] for name, _ in rules}
for suffix in ('.files', '-devel.files'):
    lst = Path(base + suffix)
    keep = []
    for line in lst.read_text().splitlines():
        item = line.split()[-1] if line else ''
        for name, needles in rules:
            if any(n in item for n in needles):
                moved[name].append(line)
                break
        else:
            keep.append(line)
    lst.write_text('\n'.join(keep) + ('\n' if keep else ''))
for name, lines in moved.items():
    out = Path(base + '-' + name + '.files')
    prev = out.read_text().splitlines() if name == 'devel' and out.exists() else []
    out.write_text('\n'.join(prev + lines) + ('\n' if prev + lines else ''))
PY

%files -f %{_builddir}/%{name}.files
%license COPYING
%license LICENCE-*.txt
%doc README

%files devel -f %{_builddir}/%{name}-devel.files

%files utils -f %{_builddir}/%{name}-utils.files
