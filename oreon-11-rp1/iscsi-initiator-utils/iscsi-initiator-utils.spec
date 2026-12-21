# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 6ecbbd21dd2a5fad335fe1d17718f535be60719bbd74f33ab4ee982ece9e500c
%global source1_hash 7973dbc4f86506289fcf64255475598a9c6e153465c73633589961d96d2621af
%global source2_hash fd7766bfba489e4de4cc57713014c2a92c06164b49b135b97c8da679832e7146
%global commit0 40f6b2944f8a8553ad57975d1f2bb512cc23d7d1
%global shortcommit0 %(c=%{commit0}; echo ${c:0:7})
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: iscsi-initiator-utils
Version: 6.2.1.13
Release: 1%{?dist}
Summary: iSCSI daemon and utility programs
License: GPL-2.0-or-later
URL: https://github.com/open-iscsi/open-iscsi
Source0: https://github.com/open-iscsi/open-iscsi/archive/%{commit0}.tar.gz#/open-iscsi-%{shortcommit0}.tar.gz
Source1: 04-iscsi
Source2: iscsi-tmpfiles.conf
Patch0: 0001-meson-don-t-hide-things-with-Wno-all.patch
Patch1: 0002-Currently-when-iscsi.service-is-installed-it-creates.patch
Patch2: 0003-Use-DBROOT-in-iscsi-starter.-Include-iscsi-starter-i.patch
Patch3: 0004-fix-systemctl-path-in-iscsi-starter.service.patch
Patch4: 0005-improved-onboot-and-shutdown-services.patch
Patch5: 0006-iscsid.conf-Fedora-Red-Hat-defaults.patch
Patch6: 0007-Disable-Data-Digests.patch
Patch7: 0008-Revert-iscsiadm-return-error-when-login-fails.patch
Patch8: 0009-Coverity-scan-fixes.patch
Patch9: 0010-use-Red-Hat-version-string-to-match-RPM-package-vers.patch
Patch10: 0011-meson-Allow-conditional-build-of-iscsiuio.patch
Patch11: 0012-meson-Conditionally-add-uio-socket-to-iscsid.conf.patch
Patch12: 0101-libiscsi.patch
Patch13: 0102-libiscsi-introduce-sessions-API.patch
Patch14: 0103-fix-libiscsi-firmware-discovery-issue-with-NULL-drec.patch
Patch15: 0104-libiscsi-build-fixes.patch

Requires: %{name}-iscsiuio >= %{version}-%{release}
Conflicts: NetworkManager < 1.20

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: patchelf
BuildRequires: flex
BuildRequires: bison
BuildRequires: doxygen
BuildRequires: kmod-devel
BuildRequires: systemd
BuildRequires: autoconf
BuildRequires: automake
BuildRequires: libtool
BuildRequires: libmount-devel
BuildRequires: openssl-devel
BuildRequires: isns-utils-devel
BuildRequires: systemd-devel
BuildRequires: git-core
%endif

%description
The iscsi package provides the server daemon for the iSCSI protocol,
as well as the utility programs used to manage it. iSCSI is a protocol
for distributed disk access using SCSI commands sent over Internet
Protocol networks.

%package devel
Summary: Development files for %{name}
Requires: %{name}%{?_isa} = %{version}-%{release}

%description devel
The %{name}-devel package contains libraries and header files for
developing applications that use %{name}.

%package iscsiuio
Summary: Userspace configuration daemon required for some iSCSI hardware
License: BSD-4-Clause
Requires: iscsi-initiator-utils = %{version}-%{release}
Recommends: logrotate

%description iscsiuio
The iscsiuio configuration daemon provides network configuration help
for some iSCSI offload hardware.

%prep
%oreon_sha256
echo '%{source1_hash}  %{SOURCE1}' | sha256sum -c -
echo '%{source2_hash}  %{SOURCE2}' | sha256sum -c -
%autosetup -n open-iscsi-%{commit0} -p1

%build
%undefine _ld_as_needed
%oreon_meson -Diqn_prefix=iqn.1994-05.com.redhat -Discsi_sbindir=%{_sbindir}
%oreon_meson_build
%oreon_make LDFLAGS="%{build_ldflags}" iqn_prefix=iqn.1994-05.com.redhat DBROOT=/var/lib/iscsi libiscsi

%install
%oreon_meson_install
install -d %{buildroot}%{_sharedstatedir}/iscsi
install -d %{buildroot}%{_sharedstatedir}/iscsi/nodes
install -d %{buildroot}%{_sharedstatedir}/iscsi/send_targets
install -d %{buildroot}%{_sharedstatedir}/iscsi/static
install -d %{buildroot}%{_sharedstatedir}/iscsi/isns
install -d %{buildroot}%{_sharedstatedir}/iscsi/slp
install -d %{buildroot}%{_sharedstatedir}/iscsi/ifaces
install -d %{buildroot}%{_rundir}/lock/iscsi
touch %{buildroot}%{_rundir}/lock/iscsi/lock
rm %{buildroot}%{_sysconfdir}/iscsi/initiatorname.iscsi
rm %{buildroot}%{_sysconfdir}/udev/rules.d/50-iscsi-firmware-login.rules
rm %{buildroot}%{_prefix}/lib/systemd/system-generators/ibft-rule-generator
rm -f %{buildroot}%{_sbindir}/brcm_iscsiuio
rm %{buildroot}%{_sbindir}/iscsi_discovery
rm %{buildroot}%{_sbindir}/iscsi_fw_login
rm %{buildroot}%{_sbindir}/iscsi_offload
rm %{buildroot}%{_mandir}/man8/iscsi_discovery.8
rm %{buildroot}%{_mandir}/man8/iscsi_fw_login.8
install -d %{buildroot}%{_libexecdir}
install -pm 755 etc/systemd/iscsi-mark-root-nodes %{buildroot}%{_libexecdir}
install -d %{buildroot}%{_prefix}/lib/NetworkManager/dispatcher.d
install -pm 755 %{SOURCE1} %{buildroot}%{_prefix}/lib/NetworkManager/dispatcher.d
install -d %{buildroot}%{_tmpfilesdir}
install -pm 644 %{SOURCE2} %{buildroot}%{_tmpfilesdir}/iscsi.conf
install -d %{buildroot}%{_libdir}
install -pm 755 libiscsi/libiscsi.so.0 %{buildroot}%{_libdir}
ln -s libiscsi.so.0 %{buildroot}%{_libdir}/libiscsi.so
install -d %{buildroot}%{_includedir}
install -pm 644 libiscsi/libiscsi.h %{buildroot}%{_includedir}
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
    ('iscsiuio', ('iscsiuio',)),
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

%post
%systemd_post iscsi.service iscsi-starter.service iscsid.service iscsid.socket iscsi-onboot.service iscsi-init.service iscsi-shutdown.service

%preun
%systemd_preun iscsi.service iscsi-starter.service iscsid.service iscsid.socket iscsi-onboot.service iscsi-init.service iscsi-shutdown.service

%postun
%systemd_postun iscsi.service iscsi-starter.service iscsid.service iscsid.socket iscsi-onboot.service iscsi-init.service iscsi-shutdown.service

%post iscsiuio
%systemd_post iscsiuio.service iscsiuio.socket

%preun iscsiuio
%systemd_preun iscsiuio.service iscsiuio.socket

%postun iscsiuio
%systemd_postun iscsiuio.service iscsiuio.socket

%files -f %{_builddir}/%{name}.files
%doc README
%dir %{_sharedstatedir}/iscsi
%dir %{_sharedstatedir}/iscsi/nodes
%dir %{_sharedstatedir}/iscsi/isns
%dir %{_sharedstatedir}/iscsi/static
%dir %{_sharedstatedir}/iscsi/slp
%dir %{_sharedstatedir}/iscsi/ifaces
%dir %{_sharedstatedir}/iscsi/send_targets
%ghost %dir %attr(0700, root, root) %{_rundir}/lock/iscsi
%ghost %attr(0600, root, root) %{_rundir}/lock/iscsi/lock
%dir %{_sysconfdir}/iscsi
%attr(0600,root,root) %config(noreplace) %{_sysconfdir}/iscsi/iscsid.conf

%files devel -f %{_builddir}/%{name}-devel.files

%files iscsiuio -f %{_builddir}/%{name}-iscsiuio.files
