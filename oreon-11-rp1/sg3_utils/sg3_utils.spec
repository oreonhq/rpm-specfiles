# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 4215e7876e786dcdbf5ae14a7c0b9549b7817cdf6f5ce0debe1d1674e0d1c900
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: sg3_utils
Version: 1.49
Release: 1%{?dist}
Summary: Utilities for devices that use SCSI command sets
License: GPL-2.0-or-later AND BSD-2-Clause
URL: https://sg.danny.cz/sg/sg3_utils.html
Source0: http://sg.danny.cz/sg/p/sg3_utils-%{version}.tar.xz
Patch0: RHEL-259877-1-rescan-scsi-bus.sh.8-add-description-and-examples.patch
Patch1: RHEL-259877-2-doc-remove-external-links-from-man-pages-and-test-da.patch
Patch2: RHEL-260341-sg_inq-avoid-including-0-bytes-in-SCSI-name-strings.patch
Patch3: RHEL-261987-sg_dd-fix-help-continuing-into-main-copy-logic.patch
Patch4: RHEL-266581-sg_inq-escape-forward-slash-in-SCSI_MODEL-and-SCSI_VENDOR.patch

Requires: sg3_utils-libs%{?_isa} = %{version}-%{release}

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: make
BuildRequires: patchelf
BuildRequires: autoconf
BuildRequires: automake
BuildRequires: libtool
BuildRequires: systemd
%endif

%description
Collection of Linux utilities for devices that use the SCSI command set.
Includes utilities to copy data based on "dd" syntax and semantics (called
sg_dd, sgp_dd and sgm_dd); check INQUIRY data and VPD pages (sg_inq); check
mode and log pages (sginfo, sg_modes and sg_logs); spin up and down
disks (sg_start); do self tests (sg_senddiag); and various other functions.

Warning: Some of these tools access the internals of your system
and the incorrect usage of them may render your system inoperable.

%package devel
Summary: Development files for %{name}
Requires: %{name}-libs%{?_isa} = %{version}-%{release}

%description devel
The %{name}-devel package contains libraries and header files for
developing applications that use %{name}.

%package libs
Summary: Shared library for sg3_utils

%description libs
This package contains the shared library for sg3_utils.

%prep
%oreon_sha256
%autosetup -p1

%build
autoreconf -vfi
%oreon_configure --disable-static
sed -i 's|^hardcode_libdir_flag_spec=.*|hardcode_libdir_flag_spec=""|g' libtool
sed -i 's|^runpath_var=LD_RUN_PATH|runpath_var=DIE_RPATH_DIE|g' libtool
sed -i 's|55-scsi-sg3_id.rules|61-scsi-sg3_id.rules|' scripts/*.rules
sed -i 's|58-scsi-sg3_symlink.rules|63-scsi-sg3_symlink.rules|' scripts/*.rules
sed -i 's|59-scsi-cciss_id.rules|65-scsi-cciss_id.rules|' scripts/*.rules
sed -i 's|59-fc-wwpn-id.rules|63-fc-wwpn-id.rules|' scripts/*.rules
%oreon_make

%install
%oreon_make_install
rm -f %{buildroot}%{_libdir}/*.la
install -p -m 755 scripts/rescan-scsi-bus.sh %{buildroot}%{_bindir}
(cd %{buildroot}%{_bindir} && ln -sf rescan-scsi-bus.sh scsi-rescan)
mkdir -p %{buildroot}%{_prefix}/lib/udev/rules.d
install -p -m 644 scripts/00-scsi-sg3_config.rules %{buildroot}%{_prefix}/lib/udev/rules.d
install -p -m 644 scripts/40-usb-blacklist.rules %{buildroot}%{_prefix}/lib/udev/rules.d
install -p -m 644 scripts/55-scsi-sg3_id.rules %{buildroot}%{_prefix}/lib/udev/rules.d/61-scsi-sg3_id.rules
install -p -m 644 scripts/58-scsi-sg3_symlink.rules %{buildroot}%{_prefix}/lib/udev/rules.d/63-scsi-sg3_symlink.rules
install -p -m 644 scripts/59-scsi-cciss_id.rules %{buildroot}%{_prefix}/lib/udev/rules.d/65-scsi-cciss_id.rules
install -p -m 644 scripts/59-fc-wwpn-id.rules %{buildroot}%{_prefix}/lib/udev/rules.d/63-fc-wwpn-id.rules
install -p -m 755 scripts/fc_wwpn_id %{buildroot}%{_prefix}/lib/udev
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
    ('libs', ('libsgutils2-1.49.so.',)),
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
%license BSD_LICENSE
%license COPYING
%doc AUTHORS COVERAGE CREDITS ChangeLog README README.sg_start

%files devel -f %{_builddir}/%{name}-devel.files

%files libs -f %{_builddir}/%{name}-libs.files
%license BSD_LICENSE COPYING
