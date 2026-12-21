# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash b43b9fe6d5eb7faf6c44f1fdd3ac25248de5733af5d00e7b517a2c8370f9d055

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap
%if %{with bootstrap}
%global compat_version 1.6.2
%global source10_hash 9346a5ccd5ca77caf6a9d2ac0d83873c04d0372414a632126df4e7a88bedff4a
%endif

Name:    ima-evm-utils
Version:        1.7
Release:        %[3 - %{with bootstrap}]%{?dist}
Summary: IMA/EVM support utilities
License: GPL-2.0-or-later
Url:     https://github.com/linux-integrity/
Source0:        https://github.com/linux-integrity//ima-evm-utils/releases/download/v%{version}/ima-evm-utils-%{version}.tar.gz

# IMA setup tools
Source2: dracut-98-integrity.conf
Source3: ima-add-sigs.sh
Source4: ima-setup.sh
Source100: policy-01-appraise-executable-and-lib-signatures
Source101: policy-02-keylime-remote-attestation
Source200: policy_list

%if %{with bootstrap}
Source10: https://github.com/linux-integrity/ima-evm-utils/releases/download/v%{compat_version}/ima-evm-utils-%{compat_version}.tar.gz
%endif

BuildRequires: asciidoc
BuildRequires: autoconf
BuildRequires: automake
BuildRequires: gcc
BuildRequires: keyutils-libs-devel
BuildRequires: libtool
BuildRequires: libxslt
BuildRequires: make
BuildRequires: openssl-devel
BuildRequires: tpm2-tss-devel
BuildRequires:  oreon-rpm-macros
Requires: %{name}-libs = %{version}-%{release}
Requires: rpm-plugin-ima
Requires: keyutils
Requires: attr

%description
The Trusted Computing Group(TCG) run-time Integrity Measurement Architecture
(IMA) maintains a list of hash values of executables and other sensitive
system files, as they are read or executed. These are stored in the file
systems extended attributes. The Extended Verification Module (EVM) prevents
unauthorized changes to these extended attributes on the file system.
ima-evm-utils is used to prepare the file system for these extended attributes.

%package libs
Summary: Libraries for %{name}
License: LGPL-2.0-or-later

# to avoid ima-evm-utils and rpm-plugin-ima being installed on upgrade
Obsoletes: ima-evm-utils < 1.6

%description libs
This package contains the libraries for applications to use
ima-evm-utils functionality.

%package devel
Summary: Development files for %{name}
Requires: %{name} = %{version}-%{release}
Requires: %{name}-libs = %{version}-%{release}

%description devel
This package provides the header files for %{name}

%prep
%oreon_sha256

%if %{with bootstrap}
echo '%{source10_hash}  %{SOURCE10}' | sha256sum -c -
%autosetup -p1 -a 10
%else
%autosetup -p1
%endif

%build
autoreconf -vif
%configure --disable-static --disable-engine --disable-debug
%make_build

%if %{with bootstrap}
pushd %{name}-%{compat_version}
autoreconf -vif
%configure --disable-static --disable-engine --disable-debug
%make_build -C src
popd
%endif

%install
%make_install
find %{buildroot} -type f -name "*.la" -delete

%if %{with bootstrap}
install -pm 755 %{name}-%{compat_version}/src/.libs/libimaevm.so.5.0.0 %{buildroot}%{_libdir}/
ln -s libimaevm.so.5.0.0 %{buildroot}%{_libdir}/libimaevm.so.5
%endif

install -D -m 644 %{SOURCE2} $RPM_BUILD_ROOT%{_datadir}/ima/dracut-98-integrity.conf

mkdir -p -m 755 $RPM_BUILD_ROOT%{_datadir}/ima/policies
while IFS= read -r policy_file
do
  install -m 644 %{_sourcedir}/policy-"$policy_file" $RPM_BUILD_ROOT%{_datadir}/ima/policies/"$policy_file"
done < %{SOURCE200}

install -D %{SOURCE3} $RPM_BUILD_ROOT%{_bindir}/ima-add-sigs
install -D %{SOURCE4} $RPM_BUILD_ROOT%{_bindir}/ima-setup

%ldconfig_scriptlets

%files
%license LICENSES.txt COPYING
%doc NEWS README AUTHORS
%{_bindir}/evmctl
%{_mandir}/man1/evmctl*

# IMA setup tools
%{_datadir}/ima/policies
%{_datadir}/ima/dracut-98-integrity.conf
%{_bindir}/ima-add-sigs
%{_bindir}/ima-setup

%files libs
%license LICENSES.txt COPYING.LGPL
%if %{with bootstrap}
%{_libdir}/libimaevm.so.5*
%endif
%{_libdir}/libimaevm.so.6*

%files devel
%{_pkgdocdir}/*.sh
%{_includedir}/imaevm.h
%{_libdir}/libimaevm.so


%changelog
%autochangelog
