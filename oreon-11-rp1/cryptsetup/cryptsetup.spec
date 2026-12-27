# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 8667085a4f59174928948b501b4a2a68f7f1cce1cfe46170b8f40fa6534742b3

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap
Summary: Utility for setting up encrypted disks
Name: cryptsetup
Version:        2.8.9
Release:        1%{?dist}
License: GPL-2.0-or-later WITH cryptsetup-OpenSSL-exception AND LGPL-2.1-or-later WITH cryptsetup-OpenSSL-exception
URL: https://gitlab.com/cryptsetup/cryptsetup
BuildRequires: autoconf, automake, libtool, gettext-devel,
BuildRequires: openssl-devel, popt-devel, device-mapper-devel
BuildRequires: libuuid-devel, gcc, json-c-devel
BuildRequires: libpwquality-devel, libblkid-devel
BuildRequires: make libssh-devel
BuildRequires: asciidoctor
BuildRequires:  oreon-rpm-macros
Requires: cryptsetup-libs = %{version}-%{release}
Requires: libpwquality >= 1.2.0
Obsoletes: %{name}-reencrypt <= %{version}
Provides: %{name}-reencrypt = %{version}

%global upstream_version %{version_no_tilde}
Source0:        https://www.kernel.org/pub/linux/utils/cryptsetup/v2.8/cryptsetup-%{version}.tar.xz

%description
The cryptsetup package contains a utility for setting up
disk encryption using dm-crypt kernel module.

%package devel
Requires: %{name}-libs%{?_isa} = %{version}-%{release}
Requires: pkgconfig
Summary: Headers and libraries for using encrypted file systems

%description devel
The cryptsetup-devel package contains libraries and header files
used for writing code that makes use of disk encryption.

%package libs
Summary: Cryptsetup shared library

%description libs
This package contains the cryptsetup shared library, libcryptsetup.

%package ssh-token
Summary: Cryptsetup LUKS2 SSH token
Requires: cryptsetup-libs = %{version}-%{release}

%description ssh-token
This package contains the LUKS2 SSH token.

%package -n veritysetup
Summary: A utility for setting up dm-verity volumes
Requires: cryptsetup-libs = %{version}-%{release}

%description -n veritysetup
The veritysetup package contains a utility for setting up
disk verification using dm-verity kernel module.

%package -n integritysetup
Summary: A utility for setting up dm-integrity volumes
Requires: cryptsetup-libs = %{version}-%{release}

%description -n integritysetup
The integritysetup package contains a utility for setting up
disk integrity protection using dm-integrity kernel module.

%prep
%oreon_sha256

%autosetup -n cryptsetup-%{upstream_version} -p 1

%build
# force regeneration of manual pages from AsciiDoc
rm -f man/*.8

./autogen.sh
%configure --enable-fips --enable-pwquality --enable-asciidoc --enable-internal-sse-argon2
%make_build

%install
%make_install
rm -rf %{buildroot}%{_libdir}/*.la
rm -rf %{buildroot}%{_libdir}/%{name}/*.la
%oreon_autosplit \
  veritysetup:%{_sbindir}/veritysetup \
  veritysetup:%{_mandir}/man8/veritysetup.* \
  integritysetup:%{_sbindir}/integritysetup \
  integritysetup:%{_mandir}/man8/integritysetup.* \
  ssh-token:%{_libdir}/%{name}/libcryptsetup-token-ssh.so \
  ssh-token:%{_sbindir}/cryptsetup-ssh \
  ssh-token:%{_mandir}/man8/cryptsetup-ssh.* \
  libs:%{_libdir}/libcryptsetup.so.* \
  libs:%{_tmpfilesdir} \
  libs:%{_datadir}/locale

%ldconfig_scriptlets -n cryptsetup-libs

%oreon_files
%license COPYING
%doc AUTHORS FAQ.md docs/*ReleaseNotes

%oreon_files -n veritysetup
%license COPYING

%oreon_files -n integritysetup
%license COPYING

%oreon_files devel
%doc docs/examples/*

%oreon_files libs
%license COPYING docs/licenses/COPYING.LGPL-2.1-or-later-WITH-cryptsetup-OpenSSL-exception
%dir %{_libdir}/%{name}/
%ghost %attr(700, -, -) %dir /run/cryptsetup

%oreon_files ssh-token
%license COPYING docs/licenses/COPYING.LGPL-2.1-or-later-WITH-cryptsetup-OpenSSL-exception


%changelog
%autochangelog
