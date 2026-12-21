# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 5db8bf8b4bfd4555482e694987908107bea0cb8c3409fb4929d6589c23785c21
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: sso-mib
Version: 0.11.0
Release: 1%{?dist}
Summary: Single sign-on with Microsoft Identity Broker
License: LGPL-2.1-only AND GPL-2.0-only AND MIT
URL: https://github.com/siemens/sso-mib
Source0: https://github.com/siemens/sso-mib/archive/v%{version}/%{name}-%{version}.tar.gz

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: patchelf
BuildRequires: dbus-daemon
BuildRequires: pkgconfig(dbus-1)
BuildRequires: pkgconfig(gio-2.0)
BuildRequires: pkgconfig(glib-2.0)
BuildRequires: pkgconfig(json-glib-1.0)
BuildRequires: pkgconfig(libjwt)
BuildRequires: cyrus-sasl-devel
BuildRequires: pkgconfig(uuid)
%endif

%description
sso-mib is a library and tools for single sign-on with the Microsoft Identity
Broker over D-Bus.

%package devel
Summary: Development files for %{name}
Requires: %{name}%{?_isa} = %{version}-%{release}

%description devel
The %{name}-devel package contains libraries and header files for
developing applications that use %{name}.

%package libs
Summary: Libraries for sso-mib

%description libs
This package contains the sso-mib shared library.

%package tool
Summary: Command line tool for sso-mib
Requires: sso-mib-libs%{?_isa} = %{version}-%{release}

%description tool
This package contains the sso-mib-tool command line client.

%package gch-smtp-o365
Summary: Git credential helper for Office 365 SMTP
Requires: sso-mib-libs%{?_isa} = %{version}-%{release}

%description gch-smtp-o365
This package contains a git credential helper for Office 365 SMTP using sso-mib.

%package sasl
Summary: SASL XOAUTH2 plugin for sso-mib
Requires: sso-mib-libs%{?_isa} = %{version}-%{release}

%description sasl
This package contains the Cyrus SASL XOAUTH2 plugin backed by sso-mib.

%prep
%oreon_sha256
%autosetup -p1

%build
%oreon_meson
%oreon_meson_build

%install
%oreon_meson_install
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
    ('tool', ('bin/sso-mib-tool', 'sso-mib-tool.1')),
    ('gch-smtp-o365', ('gch-smtp-o365',)),
    ('sasl', ('sasl2/', 'sso-mib-sasl-xoauth2')),
    ('libs', ('libsso-mib.so.',)),
]
moved = {name: [] for name, _ in rules}
for suffix in ('.files', '-devel.files'):
    lst = Path(base + suffix)
    if not lst.exists():
        continue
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
%license LICENSES/LGPL-2.1-only.txt
%doc README.md

%files devel -f %{_builddir}/%{name}-devel.files

%files tool -f %{_builddir}/%{name}-tool.files

%files gch-smtp-o365 -f %{_builddir}/%{name}-gch-smtp-o365.files

%files sasl -f %{_builddir}/%{name}-sasl.files

%files libs -f %{_builddir}/%{name}-libs.files
