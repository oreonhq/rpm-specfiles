# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 90284644e5568732c15fc4f4312fd0f09ac14c14e5b29fba3909d4da4e281b1e

Name:           clamav
Version:        1.5.5
Release:        2%{?dist}
Summary:        Anti-virus toolkit for Unix
License:        GPL-2.0-only
URL:            https://www.clamav.net/
Source0:        https://www.clamav.net/downloads/production/%{name}-%{version}.tar.gz
Patch0:         clamav-1.4.1-pointer-types.patch

BuildRequires:  oreon-rpm-macros
BuildRequires:  clang
BuildRequires:  gcc
BuildRequires:  gcc-c++
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  pkgconf
BuildRequires:  rust
BuildRequires:  cargo
BuildRequires:  pkgconfig(bzip2)
BuildRequires:  pkgconfig(check)
BuildRequires:  pkgconfig(json-c)
BuildRequires:  pkgconfig(libcurl)
BuildRequires:  pkgconfig(libpcre2-8)
BuildRequires:  pkgconfig(libsystemd)
BuildRequires:  pkgconfig(libxml-2.0)
BuildRequires:  pkgconfig(ncurses)
BuildRequires:  pkgconfig(openssl)
BuildRequires:  pkgconfig(systemd)
BuildRequires:  pkgconfig(zlib)
BuildRequires:  systemd-rpm-macros

Requires:       %{name}-lib%{?_isa} = %{version}-%{release}

%description
Clam AntiVirus is an anti-virus toolkit for Unix. It provides a
multi-threaded daemon, a command-line scanner and a tool for automatic
database updates, all built on a shared scanning library.

%package lib
Summary:        ClamAV scanning library

%description lib
Shared libraries used by ClamAV and by programs that scan with libclamav.

%package devel
Summary:        Development files for libclamav
Requires:       %{name}-lib%{?_isa} = %{version}-%{release}

%description devel
Headers and pkg-config files for building programs against libclamav.

%package update
Summary:        ClamAV virus database updater
Requires:       %{name}-lib%{?_isa} = %{version}-%{release}
%{?systemd_requires}

%description update
freshclam downloads and updates the ClamAV virus databases.

%prep
%oreon_sha256
%autosetup -p1

%build
%cmake \
  -DAPP_CONFIG_DIRECTORY=%{_sysconfdir}/clamav \
  -DBYTECODE_RUNTIME=interpreter \
  -DCLAMAV_GROUP=clamav \
  -DCLAMAV_USER=clamav \
  -DDATABASE_DIRECTORY=%{_sharedstatedir}/clamav \
  -DDO_NOT_SET_RPATH=ON \
  -DENABLE_APP=ON \
  -DENABLE_CLAMONACC=OFF \
  -DENABLE_DOXYGEN=OFF \
  -DENABLE_EXPERIMENTAL=OFF \
  -DENABLE_EXTERNAL_MSPACK=OFF \
  -DENABLE_JSON_SHARED=ON \
  -DENABLE_MAN_PAGES=ON \
  -DENABLE_MILTER=OFF \
  -DENABLE_SHARED_LIB=ON \
  -DENABLE_STATIC_LIB=OFF \
  -DENABLE_SYSTEMD=ON \
  -DENABLE_TESTS=OFF \
  -DENABLE_UNRAR=OFF \
  -DOPTIMIZE=ON
%cmake_build

%install
%cmake_install
sed -e "s:^\(Example\):\# \1:" \
    -e "s:^#\(PidFile\) .*:\1 /run/clamd.pid:" \
    -e "s/^#\(User .*\)/\1/" \
    -e "s:^\#\(LogFile\) .*:\1 %{_localstatedir}/log/clamav/clamd.log:" \
    -e "s:^\#\(LogTime\).*:\1 yes:" \
    -e "s/^#\(DatabaseDirectory .*\)/\1/" \
    -e "s:^#\(LocalSocket \)/run.*:\1/run/clamav/clamd.ctl:" \
    %{buildroot}%{_sysconfdir}/clamav/clamd.conf.sample > %{buildroot}%{_sysconfdir}/clamav/clamd.conf
sed -e "s:^\(Example\):\# \1:" \
    -e "s/^#\(DatabaseOwner .*\)/\1/" \
    -e "s:^\#\(ScriptedUpdates\).*:\1 yes:" \
    -e "s/^#\(DatabaseDirectory .*\)/\1/" \
    %{buildroot}%{_sysconfdir}/clamav/freshclam.conf.sample > %{buildroot}%{_sysconfdir}/clamav/freshclam.conf
rm -f %{buildroot}%{_sysconfdir}/clamav/clamd.conf.sample %{buildroot}%{_sysconfdir}/clamav/freshclam.conf.sample
install -d %{buildroot}%{_sysusersdir} %{buildroot}%{_tmpfilesdir}
cat > %{buildroot}%{_sysusersdir}/clamav.conf <<EOF
u clamav - "ClamAV virus scanner" %{_sharedstatedir}/clamav -
EOF
cat > %{buildroot}%{_tmpfilesdir}/clamav.conf <<EOF
d /run/clamav 0755 clamav clamav
EOF
install -d %{buildroot}%{_sharedstatedir}/clamav %{buildroot}%{_localstatedir}/log/clamav
%oreon_autosplit \
  skip:%{_sysconfdir}/clamav \
  lib:%{_libdir}/lib*.so.* \
  lib:%{_sysusersdir}/clamav.conf \
  update:%{_bindir}/freshclam \
  update:%{_mandir}/man1/freshclam.1* \
  update:%{_mandir}/man5/freshclam.conf.5* \
  update:%{_unitdir}/clamav-freshclam*

%oreon_files
%license COPYING.txt
%doc README.md NEWS.md
%config(noreplace) %{_sysconfdir}/clamav/clamd.conf
%dir %attr(0755,clamav,clamav) %{_localstatedir}/log/clamav

%oreon_files lib
%license COPYING.txt
%dir %{_sysconfdir}/clamav
%{_sysconfdir}/clamav/certs/
%dir %attr(0755,clamav,clamav) %{_sharedstatedir}/clamav

%oreon_files -n %{name}-devel

%oreon_files update
%config(noreplace) %{_sysconfdir}/clamav/freshclam.conf

%post update
%systemd_post clamav-freshclam.service

%preun update
%systemd_preun clamav-freshclam.service

%postun update
%systemd_postun_with_restart clamav-freshclam.service

%changelog
%autochangelog
