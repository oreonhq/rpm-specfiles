# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 0bf30151fe8d9d2fb59b57f6630739dfbbd16417dee69ec57d43b37335bd649a
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: udisks2
Version: 2.11.0
Release: 1%{?dist}
Summary: Disk management daemon and D-Bus interface
License: GPL-2.0-or-later AND LGPL-2.0-or-later
URL: https://github.com/storaged-project/udisks
Source0: https://github.com/storaged-project/udisks/releases/download/udisks-%{version}/udisks-%{version}.tar.bz2

Requires: libudisks2%{?_isa} = %{version}-%{release}
Requires: libblockdev
Requires: polkit
Requires: dbus
Requires: util-linux
Requires: systemd-udev
Recommends: e2fsprogs
Recommends: xfsprogs
Recommends: dosfstools
Recommends: exfatprogs
Recommends: eject
Recommends: f2fs-tools
Recommends: ntfsprogs
Recommends: ntfs-3g
Recommends: btrfs-progs

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: make
BuildRequires: patchelf
BuildRequires: gettext
BuildRequires: gcc-c++
BuildRequires: libxslt
BuildRequires: docbook-style-xsl
BuildRequires: pkgconfig(glib-2.0) >= 2.68
BuildRequires: pkgconfig(gio-unix-2.0) >= 2.50
BuildRequires: pkgconfig(polkit-gobject-1) >= 0.102
BuildRequires: pkgconfig(polkit-agent-1) >= 0.102
BuildRequires: pkgconfig(gudev-1.0) >= 165
BuildRequires: pkgconfig(udev)
BuildRequires: pkgconfig(gmodule-2.0)
BuildRequires: pkgconfig(blockdev) >= 3.4
BuildRequires: pkgconfig(blkid)
BuildRequires: pkgconfig(mount) >= 2.30
BuildRequires: pkgconfig(uuid)
BuildRequires: pkgconfig(libsystemd) >= 209
BuildRequires: pkgconfig(libacl)
BuildRequires: pkgconfig(gobject-introspection-1.0)
BuildRequires: gtk-doc
BuildRequires: systemd-rpm-macros
BuildRequires: libatasmart-devel
BuildRequires: lvm2-devel
BuildRequires: iscsi-initiator-utils-devel
BuildRequires: libstoragemgmt-devel
BuildRequires: btrfs-progs-devel
%endif

%description
Disk management daemon and D-Bus interface

%package -n libudisks2
Summary: Dynamic library to access the udisksd daemon
License: LGPL-2.0-or-later

%description -n libudisks2
This package contains the dynamic library, which provides access to the
udisksd daemon.

%package -n udisks2-lvm2
Summary: Module for LVM2
License: LGPL-2.0-or-later
Requires: udisks2%{?_isa} = %{version}-%{release}
Requires: lvm2
Requires: libblockdev

%description -n udisks2-lvm2
This package contains module for LVM2 configuration.

%package -n udisks2-btrfs
Summary: Module for BTRFS
License: LGPL-2.0-or-later
Requires: udisks2%{?_isa} = %{version}-%{release}
Requires: libblockdev

%description -n udisks2-btrfs
This package contains module for BTRFS configuration.

%package -n udisks2-iscsi
Summary: Module for iSCSI
License: LGPL-2.0-or-later
Requires: udisks2%{?_isa} = %{version}-%{release}
Requires: iscsi-initiator-utils
Provides: storaged-iscsi = %{version}-%{release}
Obsoletes: storaged-iscsi < %{version}-%{release}

%description -n udisks2-iscsi
This package contains module for iSCSI configuration.

%package -n udisks2-lsm
Summary: Module for LibStorageMgmt
License: LGPL-2.0-or-later
Requires: udisks2%{?_isa} = %{version}-%{release}
Requires: libstoragemgmt
Provides: storaged-lsm = %{version}-%{release}
Obsoletes: storaged-lsm < %{version}-%{release}

%description -n udisks2-lsm
This package contains module for LibStorageMgmt configuration.

%package -n libudisks2-devel
Summary: Development files for libudisks2
License: LGPL-2.0-or-later
Requires: libudisks2%{?_isa} = %{version}-%{release}
Recommends: libudisks2-doc

%description -n libudisks2-devel
This package contains the development files for the library libudisks2,
a dynamic library, which provides access to the udisksd daemon.

%package -n libudisks2-doc
Summary: Documentation for libudisks2
License: LGPL-2.0-or-later
BuildArch: noarch

%description -n libudisks2-doc
This package contains the API documentation for libudisks2.

%prep
%oreon_sha256
%autosetup -n udisks-%{version} -p1
sed -i data/builtin_mount_options.conf -e 's/ntfs_drivers=ntfs3,ntfs/ntfs_drivers=ntfs,ntfs3/'
sed -i data/builtin_mount_options.conf -e 's/exfat_defaults=uid=\$UID,gid=\$GID,iocharset=utf8,errors=remount-ro/&,sys_tz/'

%build
%oreon_configure \
  --disable-static \
  --enable-gtk-doc \
  --enable-smart \
  --enable-btrfs \
  --enable-lvm2 \
  --enable-iscsi \
  --enable-lsm
%oreon_make

%install
%oreon_make_install
rm -f %{buildroot}%{_libdir}/*.la
find %{buildroot} -type f | while read -r f; do
  file -b "$f" | grep -q '^ELF' || continue
  r=$(patchelf --print-rpath "$f")
  if [ -n "$r" ]; then
    chmod u+w "$f"
    patchelf --remove-rpath "$f"
  fi
done
mkdir -p %{buildroot}%{_sysconfdir}/udisks2/modules.conf.d
%oreon_filelist_devel
python3 -I - <<'PY'
import pathlib
b = pathlib.Path(r"%{_builddir}")
rules = {
    "libudisks2": ["/libudisks2.so.", "UDisks-2.0.typelib"],
    "udisks2-lvm2": ["libudisks2_lvm2.so", "UDisks2.lvm2.policy"],
    "udisks2-btrfs": ["libudisks2_btrfs.so", "UDisks2.btrfs.policy"],
    "udisks2-iscsi": ["libudisks2_iscsi.so", "UDisks2.iscsi.policy"],
    "udisks2-lsm": ["libudisks2_lsm.so", "UDisks2.lsm.policy", "udisks2_lsm.conf", "udisks2_lsm.conf.5"],
}
main = b / "%{name}.files"
dev = b / "%{name}-devel.files"
out = {k: [] for k in ["libudisks2", "udisks2-lvm2", "udisks2-btrfs", "udisks2-iscsi", "udisks2-lsm", "libudisks2-doc"]}
keep = []
for line in main.read_text().splitlines():
    p = line.split()[-1]
    for k, needles in rules.items():
        if any(n in p for n in needles):
            out[k].append(line)
            break
    else:
        keep.append(line)
main.write_text("\n".join(keep) + "\n")
dkeep = []
for line in dev.read_text().splitlines():
    p = line.split()[-1]
    if "/share/gtk-doc/" in p:
        out["libudisks2-doc"].append(line)
    else:
        dkeep.append(line)
dev.write_text("\n".join(dkeep) + "\n")
for k, lines in out.items():
    (b / (k + ".files")).write_text("\n".join(lines) + ("\n" if lines else ""))
PY

%post
%systemd_post udisks2.service
if [ -S /run/udev/control ]; then
    udevadm control --reload
    udevadm trigger
fi

%preun
%systemd_preun udisks2.service

%postun
%systemd_postun_with_restart udisks2.service

%ldconfig_scriptlets -n libudisks2

%files -f %{_builddir}/%{name}.files
%license COPYING
%dir %{_sysconfdir}/udisks2
%dir %{_sysconfdir}/udisks2/modules.conf.d
%dir %{_libdir}/udisks2
%dir %{_libdir}/udisks2/modules
%dir %{_libexecdir}/udisks2
%attr(0700,root,root) %dir %{_localstatedir}/lib/udisks2

%files -n libudisks2 -f %{_builddir}/libudisks2.files

%files -n udisks2-lvm2 -f %{_builddir}/udisks2-lvm2.files

%files -n udisks2-btrfs -f %{_builddir}/udisks2-btrfs.files

%files -n udisks2-iscsi -f %{_builddir}/udisks2-iscsi.files

%files -n udisks2-lsm -f %{_builddir}/udisks2-lsm.files

%files -n libudisks2-devel -f %{_builddir}/%{name}-devel.files

%files -n libudisks2-doc -f %{_builddir}/libudisks2-doc.files
