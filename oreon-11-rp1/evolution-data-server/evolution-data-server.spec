# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 7872fc206b682e8fd8899bb251ad8790704f7b84f3bade48700051333573253d
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: evolution-data-server
Version: 3.62.2
Release: 1%{?dist}
Summary: The Evolution Data Server package provides a unified backend for programs that work with
License: LGPL-2.1-or-later
URL: https://download.gnome.org
Source0: https://download.gnome.org/sources/evolution-data-server/3.62/evolution-data-server-%{version}.tar.xz

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: gcc-c++
BuildRequires: glibc-devel
BuildRequires: cmake
BuildRequires: ninja-build
BuildRequires: patchelf
BuildRequires: pkgconfig(gio-2.0)
BuildRequires: pkgconfig(gmodule-2.0)
BuildRequires: pkgconfig(libsoup-3.0)
BuildRequires: pkgconfig(libxml-2.0)
BuildRequires: gettext
BuildRequires: gperf
BuildRequires: pkgconfig(gio-unix-2.0)
BuildRequires: pkgconfig(glib-2.0) >= 2.68
BuildRequires: pkgconfig(gtk+-3.0) >= 3.20
BuildRequires: pkgconfig(gtk4) >= 4.4
BuildRequires: pkgconfig(json-glib-1.0) >= 1.0.4
BuildRequires: pkgconfig(uuid) >= 2.0
BuildRequires: pkgconfig(sqlite3) >= 3.7.17
BuildRequires: pkgconfig(libsecret-1) >= 0.5
BuildRequires: pkgconfig(libical-glib) >= 3.0.7
BuildRequires: pkgconfig(icu-i18n)
BuildRequires: pkgconfig(icu-uc)
BuildRequires: pkgconfig(nss)
BuildRequires: pkgconfig(nspr)
BuildRequires: pkgconfig(krb5)
BuildRequires: pkgconfig(krb5-gssapi)
BuildRequires: pkgconfig(ldap)
BuildRequires: pkgconfig(libcanberra-gtk3)
BuildRequires: pkgconfig(gobject-introspection-1.0) >= 1.59.1
BuildRequires: pkgconfig(zlib)
BuildRequires: libdb-devel
%endif

%description
The Evolution Data Server package provides a unified backend for programs that work with

%package -n libedataserver
Summary: libedataserver

%description -n libedataserver
libedataserver

%package -n libebackend
Summary: libebackend

%description -n libebackend
libebackend

%package -n libebook
Summary: libebook

%description -n libebook
libebook

%package -n libecal
Summary: libecal

%description -n libecal
libecal

%package devel
Summary: The Evolution Data Server package provides a unified backend for programs that work with
Requires: evolution-data-server%{?_isa} = %{version}-%{release}
Requires: libedataserver%{?_isa} = %{version}-%{release}
Requires: libebackend%{?_isa} = %{version}-%{release}
Requires: libebook%{?_isa} = %{version}-%{release}
Requires: libecal%{?_isa} = %{version}-%{release}

%description devel
The Evolution Data Server package provides a unified backend for programs that work with

%prep
%oreon_sha256
%autosetup -p1

%build
%oreon_cmake \
  -DCMAKE_SKIP_RPATH=ON \
  -DBUILD_TESTING=OFF \
  -DENABLE_OAUTH2_WEBKITGTK=OFF \
  -DENABLE_OAUTH2_WEBKITGTK4=OFF \
  -DENABLE_GOA=OFF \
  -DENABLE_WEATHER=OFF \
  -DENABLE_INTROSPECTION=ON \
  -DWITH_PHONENUMBER=OFF
%oreon_cmake_build

%install
%oreon_cmake_install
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
python3 - %{_builddir}/%{name}.files << 'PY'
import sys
from pathlib import Path
subs = {
    "libedataserver": ["/libedataserver.so.", "/edataserver.so."],
    "libebackend": ["/libebackend.so.", "/ebackend.so."],
    "libebook": ["/libebook.so.", "/ebook.so."],
    "libecal": ["/libecal.so.", "/ecal.so."],
}
main = Path(sys.argv[1])
rows = main.read_text().splitlines()
keep = []
moved = {key: [] for key in subs}
for line in rows:
    item = line.split()[-1] if line else ''
    hit = ''
    for key, globs in subs.items():
        if any(glob in item for glob in globs):
            hit = key
            break
    if hit:
        moved[hit].append(line)
    else:
        keep.append(line)
main.write_text('\n'.join(keep) + ('\n' if keep else ''))
for key, lines in moved.items():
    Path(str(main.parent / (key + '.files'))).write_text('\n'.join(lines) + ('\n' if lines else ''))
PY

%files -f %{_builddir}/%{name}.files
%license COPYING

%files devel -f %{_builddir}/%{name}-devel.files

%files -n libedataserver -f %{_builddir}/libedataserver.files

%files -n libebackend -f %{_builddir}/libebackend.files

%files -n libebook -f %{_builddir}/libebook.files

%files -n libecal -f %{_builddir}/libecal.files
