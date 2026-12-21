# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash c3fcf411aea9cb9643590cbc9df99fa5fe30adcac695024442973d76fa5f87bc
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: libmtp
Version: 1.1.22
Release: 1%{?dist}
Summary: Software library for MTP media players
License: LGPL-2.0-or-later AND LGPL-2.1-or-later AND LGPL-2.1-only
URL: https://libmtp.sourceforge.net/
Source0: https://github.com/libmtp/libmtp/releases/download/v1.1.22/libmtp-1.1.22.tar.gz
Patch0: 0001-disabled-foxconn-487-e111-id.-https-github.com-libmt.patch

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: make
BuildRequires: patchelf
BuildRequires: gettext-devel
BuildRequires: libtool
BuildRequires: pkgconfig(libusb-1.0)
BuildRequires: libgcrypt-devel
%endif

%description
This package provides a software library for communicating with MTP
(Media Transfer Protocol) media players, typically audio players, video
players etc.

%package devel
Summary: Development files for %{name}
Requires: %{name}%{?_isa} = %{version}-%{release}

%description devel
The %{name}-devel package contains libraries and header files for
developing applications that use %{name}.

%package examples
Summary: Example programs for libmtp
Requires: libmtp%{?_isa} = %{version}-%{release}

%description examples
This package provides example programs for communicating with MTP
devices.

%prep
%oreon_sha256
%autosetup -p1

%build
%oreon_configure \
  --disable-static \
  --with-udev=%{_prefix}/lib/udev \
  --with-udev-rules=69-libmtp.rules
%oreon_make

%install
%oreon_make_install
rm -f %{buildroot}%{_libdir}/*.la
if [ -d %{buildroot}%{_libdir}/udev ]; then
  mkdir -p %{buildroot}%{_prefix}/lib
  mv %{buildroot}%{_libdir}/udev %{buildroot}%{_prefix}/lib/
fi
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
    ('examples', ('/bin/mtp-',)),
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
%doc AUTHORS README TODO

%files devel -f %{_builddir}/%{name}-devel.files

%files examples -f %{_builddir}/%{name}-examples.files
