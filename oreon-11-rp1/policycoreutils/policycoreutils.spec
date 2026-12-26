# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 656452e4e5894091b8f8c7b67609b954d4be8526037b3c7fbb56ea121950e707
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           policycoreutils
Version:        3.12.1
Release:        1%{?dist}
Summary:        SELinux policy core utilities
License:        GPL-2.0-or-later
URL:            https://github.com/SELinuxProject/selinux
Source0:        %{url}/releases/download/v%{version}/selinux-%{version}.tar.gz
Source1:        selinux-autorelabel
Source2:        selinux-autorelabel.service
Source3:        selinux-autorelabel-mark.service
Source4:        selinux-autorelabel.target
Source5:        selinux-autorelabel-generator.sh

BuildRequires:  oreon-rpm-macros
BuildRequires:  clang
BuildRequires:  make
BuildRequires:  gettext
BuildRequires:  pam-devel
BuildRequires:  audit-libs-devel
BuildRequires:  libcap-ng-devel
BuildRequires:  libselinux-devel >= %{version}
BuildRequires:  libsemanage-devel >= %{version}
BuildRequires:  libsepol-devel >= %{version}
BuildRequires:  libsepol-static >= %{version}
BuildRequires:  systemd-rpm-macros
BuildRequires:  python3-devel
BuildRequires:  python3-setuptools
BuildRequires:  python3-build
BuildRequires:  python3-pip
BuildRequires:  python3-wheel

Requires:       libselinux-utils >= %{version}
Requires:       libsepol >= %{version}
Requires:       coreutils
Requires:       diffutils
Requires:       gawk
Requires:       grep
Requires:       rpm
Requires:       sed
Requires:       util-linux
Provides:       /sbin/fixfiles
Provides:       /sbin/restorecon
Provides:       semodule-utils = %{version}-%{release}

%description
Security-enhanced Linux is a feature of the Linux kernel and a number of
utilities with enhanced security functionality designed to add mandatory access
controls to Linux. policycoreutils contains the policy core utilities that are
required for basic operation of a SELinux system. These utilities include
load_policy to load policies, setfiles to label filesystems and newrole to
switch roles.

%prep
%oreon_sha256
%autosetup -n selinux-%{version} -p1

%build
%make_build -C policycoreutils \
    SBINDIR=%{_sbindir} \
    LSPP_PRIV=y \
    LIBDIR=%{_libdir} \
    SEMODULE_PATH=/usr/sbin \
    LIBSEPOLA=%{_libdir}/libsepol.a \
    all
%make_build -C semodule-utils \
    SBINDIR=%{_sbindir} \
    LSPP_PRIV=y \
    LIBDIR=%{_libdir} \
    LIBSEPOLA=%{_libdir}/libsepol.a \
    all
%make_build -C python     PYTHON=%{__python3}     SBINDIR=%{_sbindir}     LIBDIR=%{_libdir}     LIBSEPOLA=%{_libdir}/libsepol.a     all

%install
%make_install -C policycoreutils \
    SBINDIR=%{_sbindir} \
    LSPP_PRIV=y \
    LIBDIR=%{_libdir} \
    SEMODULE_PATH=/usr/sbin \
    LIBSEPOLA=%{_libdir}/libsepol.a
%make_install -C semodule-utils \
    SBINDIR=%{_sbindir} \
    LSPP_PRIV=y \
    LIBDIR=%{_libdir} \
    LIBSEPOLA=%{_libdir}/libsepol.a
%make_install -C python     PYTHON=%{__python3}     SBINDIR=%{_sbindir}     LIBDIR=%{_libdir}     LIBSEPOLA=%{_libdir}/libsepol.a
chmod 0755 %{buildroot}%{_bindir}/newrole
rm -f %{buildroot}%{_sbindir}/open_init_pty
rm -f %{buildroot}%{_sbindir}/run_init
rm -f %{buildroot}%{_mandir}/man8/open_init_pty.8*
rm -f %{buildroot}%{_mandir}/man8/run_init.8*
rm -f %{buildroot}%{_mandir}/ru/man8/run_init.8*
rm -f %{buildroot}%{_mandir}/ru/man8/open_init_pty.8*
rm -f %{buildroot}%{_mandir}/ru/man8/genhomedircon.8*
rm -f %{buildroot}%{_mandir}/ru/man8/semodule_deps.8*
rm -f %{buildroot}%{_sysconfdir}/pam.d/run_init*
rm -rf %{buildroot}%{_sysconfdir}/rc.d/init.d
mkdir -p %{buildroot}%{_unitdir}
mkdir -p %{buildroot}%{_prefix}/lib/systemd/system-generators
mkdir -p %{buildroot}%{_libexecdir}/selinux
install -p -m 0755 %{SOURCE1} %{buildroot}%{_libexecdir}/selinux/selinux-autorelabel
install -p -m 0644 %{SOURCE2} %{buildroot}%{_unitdir}/selinux-autorelabel.service
install -p -m 0644 %{SOURCE3} %{buildroot}%{_unitdir}/selinux-autorelabel-mark.service
install -p -m 0644 %{SOURCE4} %{buildroot}%{_unitdir}/selinux-autorelabel.target
install -p -m 0755 %{SOURCE5} %{buildroot}%{_prefix}/lib/systemd/system-generators/selinux-autorelabel-generator.sh
%oreon_autosplit \
  python3-policycoreutils:%{python3_sitelib}/seobject.py* \
  python3-policycoreutils:%{python3_sitelib}/__pycache__ \
  python3-policycoreutils:%{python3_sitelib}/sepolgen \
  python3-policycoreutils:%{python3_sitelib}/sepolicy \
  python3-policycoreutils:%{_datadir}/locale/*/LC_MESSAGES/selinux-python.mo \
  python-utils:%{_sbindir}/semanage \
  python-utils:%{_bindir}/chcat \
  python-utils:%{_bindir}/audit2allow \
  python-utils:%{_bindir}/audit2why \
  python-utils:%{_mandir}/man1/audit2allow.1* \
  python-utils:%{_mandir}/man1/audit2why.1* \
  python-utils:%{_mandir}/man8/chcat.8* \
  python-utils:%{_mandir}/man8/semanage*.8* \
  python-utils:%{_mandir}/*/man1/audit2allow.1* \
  python-utils:%{_mandir}/*/man1/audit2why.1* \
  python-utils:%{_mandir}/*/man8/chcat.8* \
  python-utils:%{_mandir}/*/man8/semanage*.8* \
  python-utils:%{_datadir}/bash-completion/completions/semanage \
  devel:%{_bindir}/sepolgen \
  devel:%{_bindir}/sepolgen-ifgen \
  devel:%{_bindir}/sepolgen-ifgen-attr-helper \
  devel:%{_sharedstatedir}/sepolgen \
  devel:/var/lib/sepolgen \
  devel:%{_bindir}/sepolicy \
  devel:%{_mandir}/man8/sepolgen.8* \
  devel:%{_mandir}/man8/sepolicy*.8* \
  devel:%{_mandir}/*/man8/sepolgen.8* \
  devel:%{_mandir}/*/man8/sepolicy*.8* \
  devel:%{_datadir}/bash-completion/completions/sepolicy \
  'skip:%{python3_sitelib}/sepolicy-%{version}.dist-info'

%package python-utils
Summary:        SELinux policy core python utilities
Requires:       python3-policycoreutils = %{version}-%{release}
Obsoletes:      policycoreutils-python <= 2.4-4
BuildArch:      noarch
Requires:       filesystem(unmerged-sbin-symlinks)
Provides:       /usr/sbin/semanage

%description python-utils
The policycoreutils-python-utils package contains the management tools used to manage
an SELinux environment.

%package -n python3-policycoreutils
Summary:        SELinux policy core python3 interfaces
Requires:       policycoreutils = %{version}-%{release}
Requires:       python3-libsemanage >= %{version}
Requires:       python3-libselinux
Requires:       python3-audit
Requires:       checkpolicy
Requires:       python3-setools >= 4.4.0
Requires:       python3-distro
BuildArch:      noarch

%description -n python3-policycoreutils
The python3-policycoreutils package contains the interfaces that can be used
by python 3 in an SELinux environment.

%package devel
Summary:        SELinux policy core policy devel utilities
Requires:       policycoreutils-python-utils = %{version}-%{release}
Requires:       make
Requires:       python3-libdnf5
Requires:       (selinux-policy-devel if selinux-policy)

%description devel
The policycoreutils-devel package contains the management tools used to develop policy in an SELinux environment.

%post
%systemd_post selinux-autorelabel-mark.service

%preun
%systemd_preun selinux-autorelabel-mark.service

%postun
%systemd_postun selinux-autorelabel-mark.service

%oreon_files
%license policycoreutils/LICENSE
%doc README.md

%oreon_files python-utils

%oreon_files -n python3-policycoreutils
%{python3_sitelib}/sepolicy-%{version}.dist-info

%oreon_files devel

%changelog
%autochangelog
