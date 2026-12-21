# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash cb23ab505cabaf616dacfc199f710f883329e8782ca3aa67548bdb7181d62fab
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: fwupd
Version: 2.1.10
Release: 1%{?dist}
Summary: Firmware update daemon
License: LGPL-2.1-or-later
URL: https://github.com/fwupd/fwupd
Source0: https://github.com/fwupd/fwupd/releases/download/2.1.10/fwupd-2.1.10.tar.xz

Requires: shared-mime-info
Recommends: udisks2
Recommends: jq
Recommends: passim
Recommends: fwupd-plugin-modem-manager
Recommends: fwupd-efi
Recommends: fwupd-plugin-uefi-capsule-data
Suggests: bluez
Obsoletes: dbxtool < 9
Provides: dbxtool
Obsoletes: fwupd-plugin-flashrom < 2.1.4

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: patchelf
BuildRequires: gettext
BuildRequires: hwdata
BuildRequires: libxmlb-devel >= 0.3.30
BuildRequires: libusb1-devel
BuildRequires: libcurl-devel
BuildRequires: polkit-devel
BuildRequires: python3-packaging
BuildRequires: python3-jinja2
BuildRequires: sqlite-devel
BuildRequires: systemd
BuildRequires: systemd-devel
BuildRequires: libblkid-devel
BuildRequires: readline-devel
BuildRequires: libmnl-devel
BuildRequires: passim-devel
BuildRequires: libjcat-devel
BuildRequires: gobject-introspection-devel
BuildRequires: gi-docgen
BuildRequires: gnutls-devel
BuildRequires: gnutls-utils
BuildRequires: vala
BuildRequires: pkgconfig(bash-completion)
BuildRequires: libdrm-devel
BuildRequires: polkit
BuildRequires: ModemManager-glib-devel
BuildRequires: libqmi-devel
BuildRequires: libmbim-devel
BuildRequires: tpm2-tss-devel
BuildRequires: python3
BuildRequires: python3-gobject
BuildRequires: python3-pycairo
BuildRequires: pango-devel
BuildRequires: cairo-devel
BuildRequires: cairo-gobject-devel
BuildRequires: freetype
BuildRequires: fontconfig
BuildRequires: fonts-noto
BuildRequires: fonts-noto-extra
BuildRequires: pkgconfig(bluez)
BuildRequires: pkgconfig(json-glib-1.0)
BuildRequires: pkgconfig(gudev-1.0)
BuildRequires: pkgconfig(gio-unix-2.0)
BuildRequires: systemd-rpm-macros
%endif

%description
fwupd is a daemon to allow session software to update device firmware on your
local machine. It is designed for desktops, but this project is probably
useful for server and embedded systems too.

%package devel
Summary: Development files for %{name}
Requires: %{name}%{?_isa} = %{version}-%{release}

%description devel
The %{name}-devel package contains libraries and header files for
developing applications that use %{name}.

%package plugin-modem-manager
Summary: ModemManager plugin for fwupd
Requires: fwupd%{?_isa} = %{version}-%{release}

%description plugin-modem-manager
This package contains the ModemManager plugin for fwupd, used to update modem firmware.

%package plugin-uefi-capsule-data
Summary: UEFI capsule splash images for fwupd
Requires: fwupd%{?_isa} = %{version}-%{release}

%description plugin-uefi-capsule-data
This package contains the pre-rendered splash images shown during UEFI capsule
firmware updates.

%prep
%oreon_sha256
%autosetup -p1

%build
%oreon_meson -Dumockdev_tests=disabled -Ddocs=enabled -Dtests=false -Dplugin_modem_manager=enabled -Dpassim=enabled -Dhsi=enabled -Dvalgrind=disabled -Dman=true -Dsystemd_unit_user="" -Dbluez=enabled -Dsupported_build=enabled
%oreon_meson_build

%install
%oreon_meson_install
mkdir -p --mode=0700 %{buildroot}%{_localstatedir}/lib/fwupd
mkdir -p %{buildroot}%{_localstatedir}/cache/fwupd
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
    ('plugin-uefi-capsule-data', ('uefi-capsule-ux.zip',)),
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
python3 - %{_builddir}/%{name} << 'PY'
import sys
from pathlib import Path
base = sys.argv[1]
rules = [
    ('plugin-modem-manager', ('libfu_plugin_modem_manager.so',)),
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
%systemd_post fwupd.service fwupd-refresh.timer

%preun
%systemd_preun fwupd.service fwupd-refresh.timer

%postun
%systemd_postun_with_restart fwupd.service fwupd-refresh.timer

%files -f %{_builddir}/%{name}.files
%license COPYING
%doc README.md
%config(noreplace) %{_sysconfdir}/fwupd/fwupd.conf
%dir %{_sysconfdir}/fwupd
%dir %{_sysconfdir}/fwupd/remotes.d
%dir %{_libexecdir}/fwupd
%dir %{_libdir}/fwupd-%{version}
%dir %{_datadir}/fwupd
%dir %{_localstatedir}/lib/fwupd
%dir %{_localstatedir}/cache/fwupd

%files devel -f %{_builddir}/%{name}-devel.files

%files plugin-modem-manager -f %{_builddir}/%{name}-plugin-modem-manager.files

%files plugin-uefi-capsule-data -f %{_builddir}/%{name}-plugin-uefi-capsule-data.files
