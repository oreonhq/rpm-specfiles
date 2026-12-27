# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 1971a88810afa93f9b82699e6c4a948664edef5aa91b19f1ffacb98b7093c588
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

%define min_rhel 9
%define min_fedora 41

%define arches_qemu_kvm         %{ix86} x86_64 %{power64} aarch64 s390x riscv64

%define arches_64bit            x86_64 %{power64} aarch64 s390x riscv64
%define arches_x86              %{ix86} x86_64

%define arches_systemtap_64bit  %{arches_64bit}
%define arches_dmidecode        %{arches_x86} aarch64 riscv64
%define arches_xen              %{arches_x86} aarch64
%define arches_vbox             %{arches_x86}
%define arches_zfs              %{arches_x86} %{power64} %{arm}
%define arches_numactl          %{arches_x86} %{power64} aarch64 s390x
%define arches_numad            %{arches_x86} %{power64} aarch64
%define arches_ch               x86_64 aarch64

%define with_libvirtd      0%{!?_without_libvirtd:1}

%define with_lxc           0%{!?_without_lxc:1}
%define with_libxl         0%{!?_without_libxl:1}
%define with_vbox          0%{!?_without_vbox:1}
%define with_ch            0%{!?_without_ch:1}

%ifarch %{arches_64bit}
    %define with_qemu      0%{!?_without_qemu:1}
%else
        %define with_qemu  0%{!?_without_qemu:1}
%endif

%ifarch %{arches_qemu_kvm}
    %define with_qemu_kvm      %{with_qemu}
%else
    %define with_qemu_kvm      0
%endif

    %define with_account_add 1

%define with_qemu_tcg      %{with_qemu}

%if ! %{with_qemu_tcg} && ! %{with_qemu_kvm}
    %define with_qemu 0
%endif

%define with_openvz        0%{!?_without_openvz:1}
%define with_vmware        0%{!?_without_vmware:1}
%define with_esx           0%{!?_without_esx:1}
%define with_hyperv        0%{!?_without_hyperv:1}

%define with_storage_gluster 0%{!?_without_storage_gluster:1}

    %define with_storage_zfs      0

%define with_storage_iscsi_direct 0%{!?_without_storage_iscsi_direct:1}

%define with_numactl          0%{!?_without_numactl:1}

%define with_fuse             0
%define with_sanlock          0
%define with_numad            0
%define with_nbdkit           0
%define with_nbdkit_config_default 0
%define with_firewalld_zone   0
%define with_netcf            0
%define with_libssh2          0
%define with_wireshark        0
%define with_libssh           0
%define with_dmidecode        0

%ifnarch %{arches_xen}
    %define with_libxl 0
%endif
%ifnarch %{arches_vbox}
    %define with_vbox 0
%endif
%ifnarch %{arches_numactl}
    %define with_numactl 0
%endif
%ifnarch %{arches_zfs}
    %define with_storage_zfs 0
%endif
%ifnarch %{arches_ch}
    %define with_ch 0
%endif

%define with_firewalld_zone 0%{!?_without_firewalld_zone:1}

%if %{with_lxc}
    %define with_fuse      0%{!?_without_fuse:1}
%endif

%define with_wireshark 0%{!?_without_wireshark:1}
%define wireshark_plugindir %(pkg-config --variable plugindir wireshark)/epan

%define with_libssh 0%{!?_without_libssh:1}

%if %{with_qemu} || %{with_lxc}
    %ifarch %{arches_numad}
        %define with_numad    0%{!?_without_numad:1}
    %endif
%endif

%if %{with_qemu}
%endif

%ifarch %{arches_dmidecode}
    %define with_dmidecode 0%{!?_without_dmidecode:1}
%endif

%define with_modular_daemons 0

    %define prefer_nftables 0
    %define firewall_backend_priority iptables,nftables

%define qemu_user  qemu
%define qemu_group  qemu

%define qemu_moddir %{_libdir}/qemu
%define qemu_datadir %{_datadir}/qemu

%define with_native 0%{!?_without_native:1}

%define with_mingw32 0
%define with_mingw64 0

%if !%{with_native}
    %global debug_package %{nil}
%endif

%define with_openvz 0
%define with_vbox 0
%define with_vmware 0
%define with_libxl 0
%define with_lxc 0
%define with_ch 0
%define with_qemu 0
%define with_qemu_kvm 0
%define with_qemu_tcg 0
%define with_storage_gluster 0
%define with_storage_iscsi_direct 0
%define with_hyperv 0
%define with_wireshark 0
%define with_nbdkit 0
%define with_fuse 0
%define with_numad 0
%define with_mingw32 0
%define with_mingw64 0

    %define enable_werror -Dwerror=false -Dgit_werror=disabled

%define tls_priority "@LIBVIRT,SYSTEM"

%define libvirt_sysconfig_pre() \
    for sc in %{?*} ; do \
        test -f "%{_sysconfdir}/sysconfig/${sc}.rpmsave" || continue ; \
        mv -v "%{_sysconfdir}/sysconfig/${sc}.rpmsave" "%{_sysconfdir}/sysconfig/${sc}.rpmsave.old" ; \
    done \
    %{nil}
%define libvirt_sysconfig_posttrans() \
    for sc in %{?*} ; do \
        test -f "%{_sysconfdir}/sysconfig/${sc}.rpmsave" || continue ; \
        mv -v "%{_sysconfdir}/sysconfig/${sc}.rpmsave" "%{_sysconfdir}/sysconfig/${sc}" ; \
    done \
    %{nil}

Summary: Library providing a simple virtualization API
Name: libvirt
Version: 12.10.0
Release: 1%{?dist}
License: GPL-2.0-or-later AND LGPL-2.1-only AND LGPL-2.1-or-later AND OFL-1.1
URL: https://libvirt.org/

%if %(echo %{version} | grep "\.0$" >/dev/null; echo $?) == 1
    %define mainturl stable_updates/
%endif
Source0:        https://download.libvirt.org/%{?mainturl}libvirt-%{version}.tar.xz

%if %{with_libvirtd}
Requires: libvirt-daemon = %{version}-%{release}
%else
Obsoletes: libvirt-daemon < %{version}-%{release}
%endif
Requires: libvirt-daemon-config-network = %{version}-%{release}
Requires: libvirt-daemon-config-nwfilter = %{version}-%{release}
%if %{with_libxl}
Requires: libvirt-daemon-driver-libxl = %{version}-%{release}
%endif
%if %{with_lxc}
Requires: libvirt-daemon-driver-lxc = %{version}-%{release}
%endif
%if %{with_qemu}
Requires: libvirt-daemon-driver-qemu = %{version}-%{release}
Requires: libvirt-client-qemu = %{version}-%{release}
%endif
Obsoletes: libvirt-daemon-driver-uml <= 5.0.0
Obsoletes: libvirt-daemon-uml <= 5.0.0
%if %{with_vbox}
Requires: libvirt-daemon-driver-vbox = %{version}-%{release}
%endif
%if %{with_ch}
Requires: libvirt-daemon-driver-ch = %{version}-%{release}
%endif
Requires: libvirt-daemon-driver-nwfilter = %{version}-%{release}
Requires: libvirt-daemon-driver-interface = %{version}-%{release}
Requires: libvirt-daemon-driver-secret = %{version}-%{release}
Requires: libvirt-daemon-driver-storage = %{version}-%{release}
Requires: libvirt-daemon-driver-network = %{version}-%{release}
Requires: libvirt-daemon-driver-nodedev = %{version}-%{release}
Requires: libvirt-client = %{version}-%{release}
Requires: libvirt-libs = %{version}-%{release}

BuildRequires: oreon-rpm-macros
BuildRequires: clang
BuildRequires: gcc
BuildRequires: python3-docutils
BuildRequires: meson >= 0.56.0
BuildRequires: make
BuildRequires: ninja-build
BuildRequires: git-core
BuildRequires: perl-interpreter
BuildRequires: python3
BuildRequires: python3-pytest
BuildRequires: libxml2
BuildRequires: libxslt
BuildRequires: gettext
BuildRequires: systemd-rpm-macros
BuildRequires: gawk
BuildRequires: hostname
%if %{with_native}
    %if %{with_libxl}
BuildRequires: xen-devel
    %endif
BuildRequires: glib2-devel >= 2.66
BuildRequires: libxml2-devel
BuildRequires: readline-devel
BuildRequires: pkgconfig(bash-completion) >= 2.0
BuildRequires: libtasn1-devel
BuildRequires: gnutls-devel
BuildRequires: libattr-devel
BuildRequires: libblkid-devel >= 2.17
BuildRequires: augeas
BuildRequires: systemd-devel >= 185
BuildRequires: libpciaccess-devel >= 0.10.9
BuildRequires: json-c-devel
    %if %{with_sanlock}
BuildRequires: sanlock-devel >= 2.4
    %endif
BuildRequires: libpcap-devel >= 1.5.0
BuildRequires: libnl3-devel
BuildRequires: libselinux-devel
BuildRequires: cyrus-sasl-devel
    %if %{with_qemu}
BuildRequires: libacl-devel
BuildRequires: /usr/bin/qemu-img
    %endif
    %if %{with_nbdkit}
BuildRequires: libnbd-devel
    %endif
    %if %{with_storage_iscsi_direct}
BuildRequires: libiscsi-devel
    %endif
BuildRequires: parted-devel
BuildRequires: device-mapper-devel
BuildRequires: pkgconfig(devmapper)
    %if %{with_storage_gluster}
BuildRequires: glusterfs-api-devel >= 3.4.1
BuildRequires: glusterfs-devel >= 3.4.1
    %endif
    %if %{with_numactl}
BuildRequires: numactl-devel
    %endif
BuildRequires: libcap-ng-devel >= 0.5.0
    %if %{with_fuse}
BuildRequires: fuse3-devel
    %endif
    %if %{with_libssh2}
BuildRequires: libssh2-devel >= 1.3.0
    %endif
    %if %{with_netcf}
BuildRequires: netcf-devel >= 0.2.2
    %endif
    %if %{with_esx}
BuildRequires: libcurl-devel
    %endif
    %if %{with_hyperv}
BuildRequires: libwsman-devel >= 2.6.3
    %endif
BuildRequires: audit-libs-devel
BuildRequires: systemtap-sdt-devel
BuildRequires: /usr/bin/dtrace
    %if %{with_wireshark}
BuildRequires: wireshark-devel
    %endif
    %if %{with_libssh}
BuildRequires: libssh-devel >= 0.8.1
    %endif
BuildRequires: libtirpc-devel
    %if %{with_firewalld_zone}
BuildRequires: firewalld-filesystem
    %endif
%endif

%if %{with_mingw32}
BuildRequires: mingw32-filesystem
BuildRequires: mingw32-gcc
BuildRequires: mingw32-binutils
BuildRequires: mingw32-glib2 >= 2.48
BuildRequires: mingw32-gnutls
BuildRequires: mingw32-gettext
BuildRequires: mingw32-libxml2
BuildRequires: mingw32-portablexdr
BuildRequires: mingw32-dlfcn
BuildRequires: mingw32-libssh2
BuildRequires: mingw32-curl
%endif
%if %{with_mingw64}
BuildRequires: mingw64-filesystem
BuildRequires: mingw64-gcc
BuildRequires: mingw64-binutils
BuildRequires: mingw64-glib2 >= 2.48
BuildRequires: mingw64-gnutls
BuildRequires: mingw64-gettext
BuildRequires: mingw64-libxml2
BuildRequires: mingw64-portablexdr
BuildRequires: mingw64-dlfcn
BuildRequires: mingw64-libssh2
BuildRequires: mingw64-curl
%endif

%description
Libvirt is a C toolkit to interact with the virtualization capabilities
of recent versions of Linux (and other OSes). The main package includes
the libvirtd server exporting the virtualization support.

%if %{with_native}
%package docs
Summary: API reference and website documentation

%description docs
Includes the API reference for the libvirt C library, and a complete
copy of the libvirt.org website documentation.

%package daemon
Summary: Server side daemon and supporting files for libvirt library

Requires: libvirt-libs = %{version}-%{release}
Requires: libvirt-daemon-common = %{version}-%{release}
Requires: libvirt-daemon-lock = %{version}-%{release}
Requires: libvirt-daemon-plugin-lockd = %{version}-%{release}
Requires: libvirt-daemon-log = %{version}-%{release}
Requires: libvirt-daemon-proxy = %{version}-%{release}

%description daemon
Server side daemon required to manage the virtualization capabilities
of recent versions of Linux. Requires a hypervisor specific sub-RPM
for specific drivers.

%package daemon-common
Summary: Files and utilities used by daemons
Requires: libvirt-libs = %{version}-%{release}
Recommends: libvirt-client = %{version}-%{release}
Requires: kmod
Requires: iproute
Requires: iproute-tc
Requires: polkit >= 0.112
    %if %{with_dmidecode}
Requires: dmidecode
    %endif
Requires(posttrans): /usr/bin/systemctl
Requires(preun): /usr/bin/systemctl
Requires: dbus
    %if %{with_account_add}
Requires(pre): shadow-utils
    %endif
Requires: gettext

Obsoletes: libvirt-admin < 7.3.0
Provides: libvirt-admin = %{version}-%{release}
Obsoletes: libvirt-bash-completion < 7.3.0

%description daemon-common
Miscellaneous files and utilities used by other libvirt daemons

%package daemon-lock
Summary: Server side daemon for managing locks
Requires: libvirt-libs = %{version}-%{release}

%description daemon-lock
Server side daemon used to manage locks held against virtual machine
resources

%package daemon-plugin-lockd
Summary: lockd client plugin for virtlockd
Requires: libvirt-libs = %{version}-%{release}
Requires: libvirt-daemon-common = %{version}-%{release}
Requires: libvirt-daemon-lock = %{version}-%{release}

%description daemon-plugin-lockd
A client-side plugin that implements disk locking using POSIX fcntl advisory
locks via communication with the virtlockd daemon

%package daemon-log
Summary: Server side daemon for managing logs
Requires: libvirt-libs = %{version}-%{release}

%description daemon-log
Server side daemon used to manage logs from virtual machine consoles

%package daemon-proxy
Summary: Server side daemon providing libvirtd proxy
Requires: libvirt-libs = %{version}-%{release}
Recommends: /usr/bin/nc

%description daemon-proxy
Server side daemon providing functionality previously provided by
the monolithic libvirtd

%package daemon-config-network
Summary: Default configuration files for the libvirtd daemon

Requires: libvirt-daemon-driver-network = %{version}-%{release}

%description daemon-config-network
Default configuration files for setting up NAT based networking

%package daemon-config-nwfilter
Summary: Network filter configuration files for the libvirtd daemon

Requires: libvirt-daemon-driver-nwfilter = %{version}-%{release}

%description daemon-config-nwfilter
Network filter configuration files for cleaning guest traffic

%package daemon-driver-network
Summary: Network driver plugin for the libvirtd daemon
Requires: libvirt-daemon-common = %{version}-%{release}
Requires: libvirt-libs = %{version}-%{release}
Requires: dnsmasq >= 2.41
    %if %{prefer_nftables}
Requires: nftables
    %else
Requires: iptables
    %endif

%description daemon-driver-network
The network driver plugin for the libvirtd daemon, providing
an implementation of the virtual network APIs using the Linux
bridge capabilities.

%package daemon-driver-nwfilter
Summary: Nwfilter driver plugin for the libvirtd daemon
Requires: libvirt-daemon-common = %{version}-%{release}
Requires: libvirt-libs = %{version}-%{release}
    %if %{prefer_nftables}
Requires: nftables
    %else
Requires: iptables
Requires: ebtables
    %endif

%description daemon-driver-nwfilter
The nwfilter driver plugin for the libvirtd daemon, providing
an implementation of the firewall APIs using the ebtables,
iptables and ip6tables capabilities

%package daemon-driver-nodedev
Summary: Nodedev driver plugin for the libvirtd daemon
Requires: libvirt-daemon-common = %{version}-%{release}
Requires: libvirt-libs = %{version}-%{release}
Requires: systemd >= 185
Requires: mdevctl
Requires: module-init-tools

%description daemon-driver-nodedev
The nodedev driver plugin for the libvirtd daemon, providing
an implementation of the node device APIs using the udev
capabilities.

%package daemon-driver-interface
Summary: Interface driver plugin for the libvirtd daemon
Requires: libvirt-daemon-common = %{version}-%{release}
Requires: libvirt-libs = %{version}-%{release}
    %if %{with_netcf}
Requires: netcf-libs >= 0.2.2
    %endif

%description daemon-driver-interface
The interface driver plugin for the libvirtd daemon, providing
an implementation of the host network interface APIs.

%package daemon-driver-secret
Summary: Secret driver plugin for the libvirtd daemon
Requires: libvirt-daemon-common = %{version}-%{release}
Requires: libvirt-libs = %{version}-%{release}

%description daemon-driver-secret
The secret driver plugin for the libvirtd daemon, providing
an implementation of the secret key APIs.

%package daemon-driver-storage-core
Summary: Storage driver plugin including base backends for the libvirtd daemon
Requires: libvirt-daemon-common = %{version}-%{release}
Requires: libvirt-libs = %{version}-%{release}
Recommends: nfs-utils
Requires: util-linux
Requires: scrub
    %if %{with_qemu}
Requires: /usr/bin/qemu-img
    %endif
Obsoletes: libvirt-daemon-driver-storage-sheepdog < 8.8.0

%description daemon-driver-storage-core
The storage driver plugin for the libvirtd daemon, providing
an implementation of the storage APIs using files, local disks, LVM, SCSI,
iSCSI, and multipath storage.

%package daemon-driver-storage-logical
Summary: Storage driver plugin for lvm volumes
Requires: libvirt-daemon-driver-storage-core = %{version}-%{release}
Requires: libvirt-libs = %{version}-%{release}
Requires: lvm2

%description daemon-driver-storage-logical
The storage driver backend adding implementation of the storage APIs for block
volumes using lvm.

%package daemon-driver-storage-disk
Summary: Storage driver plugin for disk
Requires: libvirt-daemon-driver-storage-core = %{version}-%{release}
Requires: libvirt-libs = %{version}-%{release}
Requires: parted
Requires: device-mapper

%description daemon-driver-storage-disk
The storage driver backend adding implementation of the storage APIs for block
volumes using the host disks.

%package daemon-driver-storage-scsi
Summary: Storage driver plugin for local scsi devices
Requires: libvirt-daemon-driver-storage-core = %{version}-%{release}
Requires: libvirt-libs = %{version}-%{release}

%description daemon-driver-storage-scsi
The storage driver backend adding implementation of the storage APIs for scsi
host devices.

%package daemon-driver-storage-iscsi
Summary: Storage driver plugin for iscsi
Requires: libvirt-daemon-driver-storage-core = %{version}-%{release}
Requires: libvirt-libs = %{version}-%{release}
Requires: iscsi-initiator-utils

%description daemon-driver-storage-iscsi
The storage driver backend adding implementation of the storage APIs for iscsi
volumes using the host iscsi stack.

    %if %{with_storage_iscsi_direct}
%package daemon-driver-storage-iscsi-direct
Summary: Storage driver plugin for iscsi-direct
Requires: libvirt-daemon-driver-storage-core = %{version}-%{release}
Requires: libvirt-libs = %{version}-%{release}

%description daemon-driver-storage-iscsi-direct
The storage driver backend adding implementation of the storage APIs for iscsi
volumes using libiscsi direct connection.
    %endif

%package daemon-driver-storage-mpath
Summary: Storage driver plugin for multipath volumes
Requires: libvirt-daemon-driver-storage-core = %{version}-%{release}
Requires: libvirt-libs = %{version}-%{release}
Requires: device-mapper

%description daemon-driver-storage-mpath
The storage driver backend adding implementation of the storage APIs for
multipath storage using device mapper.

    %if %{with_storage_gluster}
%package daemon-driver-storage-gluster
Summary: Storage driver plugin for gluster
Requires: libvirt-daemon-driver-storage-core = %{version}-%{release}
Requires: libvirt-libs = %{version}-%{release}
        %if 0%{?with_storage_gluster}
Requires: /usr/sbin/gluster
        %endif

%description daemon-driver-storage-gluster
The storage driver backend adding implementation of the storage APIs for gluster
volumes using libgfapi.
    %endif

    %if %{with_storage_zfs}
%package daemon-driver-storage-zfs
Summary: Storage driver plugin for ZFS
Requires: libvirt-daemon-driver-storage-core = %{version}-%{release}
Requires: libvirt-libs = %{version}-%{release}

%description daemon-driver-storage-zfs
The storage driver backend adding implementation of the storage APIs for
ZFS volumes.
    %endif

%package daemon-driver-storage
Summary: Storage driver plugin including all backends for the libvirtd daemon
Requires: libvirt-daemon-driver-storage-core = %{version}-%{release}
Requires: libvirt-daemon-driver-storage-disk = %{version}-%{release}
Requires: libvirt-daemon-driver-storage-logical = %{version}-%{release}
Requires: libvirt-daemon-driver-storage-scsi = %{version}-%{release}
Requires: libvirt-daemon-driver-storage-iscsi = %{version}-%{release}
Requires: libvirt-daemon-driver-storage-mpath = %{version}-%{release}
    %if %{with_storage_iscsi_direct}
Requires: libvirt-daemon-driver-storage-iscsi-direct = %{version}-%{release}
    %endif
    %if %{with_storage_gluster}
Requires: libvirt-daemon-driver-storage-gluster = %{version}-%{release}
    %endif

%description daemon-driver-storage
The storage driver plugin for the libvirtd daemon, providing
an implementation of the storage APIs using LVM, iSCSI,
parted and more.

    %if %{with_qemu}
%package daemon-driver-qemu
Summary: QEMU driver plugin for the libvirtd daemon
Requires: libvirt-daemon-common = %{version}-%{release}
Requires: libvirt-daemon-log = %{version}-%{release}
Requires: libvirt-libs = %{version}-%{release}
Requires: /usr/bin/qemu-img
Requires: gzip
Requires: bzip2
Requires: lzop
Requires: xz
Requires: zstd
Requires: systemd-container
Requires: swtpm-tools
        %if %{with_numad}
Requires: numad
        %endif
        %if %{with_nbdkit}
Recommends: nbdkit
Recommends: nbdkit-curl-plugin
Recommends: nbdkit-ssh-plugin
        %endif

%description daemon-driver-qemu
The qemu driver plugin for the libvirtd daemon, providing
an implementation of the hypervisor driver APIs using
QEMU
    %endif

    %if %{with_lxc}
%package daemon-driver-lxc
Summary: LXC driver plugin for the libvirtd daemon
Requires: libvirt-daemon-common = %{version}-%{release}
Requires: libvirt-libs = %{version}-%{release}
Requires: libvirt-daemon-driver-network = %{version}-%{release}
Requires: systemd-container
Requires: module-init-tools
        %if %{with_numad}
Requires: numad
        %endif

%description daemon-driver-lxc
The LXC driver plugin for the libvirtd daemon, providing
an implementation of the hypervisor driver APIs using
the Linux kernel
    %endif

    %if %{with_vbox}
%package daemon-driver-vbox
Summary: VirtualBox driver plugin for the libvirtd daemon
Requires: libvirt-daemon-common = %{version}-%{release}
Requires: libvirt-libs = %{version}-%{release}

%description daemon-driver-vbox
The vbox driver plugin for the libvirtd daemon, providing
an implementation of the hypervisor driver APIs using
VirtualBox
    %endif

    %if %{with_libxl}
%package daemon-driver-libxl
Summary: Libxl driver plugin for the libvirtd daemon
Requires: libvirt-daemon-common = %{version}-%{release}
Requires: libvirt-libs = %{version}-%{release}
Obsoletes: libvirt-daemon-driver-xen < 4.3.0

%description daemon-driver-libxl
The Libxl driver plugin for the libvirtd daemon, providing
an implementation of the hypervisor driver APIs using
Libxl
    %endif

    %if %{with_qemu_tcg}
%package daemon-qemu
Summary: Server side daemon & driver required to run QEMU guests

        %if %{with_modular_daemons}
Requires: libvirt-daemon-common = %{version}-%{release}
Requires: libvirt-daemon-log = %{version}-%{release}
Requires: libvirt-daemon-lock = %{version}-%{release}
Requires: libvirt-daemon-plugin-lockd = %{version}-%{release}
Requires: libvirt-daemon-proxy = %{version}-%{release}
Recommends: libvirt-daemon = %{version}-%{release}
        %else
Requires: libvirt-daemon = %{version}-%{release}
        %endif
Requires: libvirt-daemon-driver-qemu = %{version}-%{release}
Requires: libvirt-daemon-driver-interface = %{version}-%{release}
Requires: libvirt-daemon-driver-network = %{version}-%{release}
Requires: libvirt-daemon-driver-nodedev = %{version}-%{release}
Requires: libvirt-daemon-driver-nwfilter = %{version}-%{release}
Requires: libvirt-daemon-driver-secret = %{version}-%{release}
Requires: libvirt-daemon-driver-storage = %{version}-%{release}
Requires: libvirt-ssh-proxy = %{version}-%{release}
Requires: qemu

%description daemon-qemu
Server side daemon and driver required to manage the virtualization
capabilities of the QEMU TCG emulators
    %endif

    %if %{with_qemu_kvm}
%package daemon-kvm
Summary: Server side daemon & driver required to run KVM guests

        %if %{with_modular_daemons}
Requires: libvirt-daemon-common = %{version}-%{release}
Requires: libvirt-daemon-log = %{version}-%{release}
Requires: libvirt-daemon-lock = %{version}-%{release}
Requires: libvirt-daemon-plugin-lockd = %{version}-%{release}
Requires: libvirt-daemon-proxy = %{version}-%{release}
Recommends: libvirt-daemon = %{version}-%{release}
        %else
Requires: libvirt-daemon = %{version}-%{release}
        %endif
Requires: libvirt-daemon-driver-qemu = %{version}-%{release}
Requires: libvirt-daemon-driver-interface = %{version}-%{release}
Requires: libvirt-daemon-driver-network = %{version}-%{release}
Requires: libvirt-daemon-driver-nodedev = %{version}-%{release}
Requires: libvirt-daemon-driver-nwfilter = %{version}-%{release}
Requires: libvirt-daemon-driver-secret = %{version}-%{release}
Requires: libvirt-daemon-driver-storage = %{version}-%{release}
Requires: libvirt-ssh-proxy = %{version}-%{release}
Requires: qemu-kvm

%description daemon-kvm
Server side daemon and driver required to manage the virtualization
capabilities of the KVM hypervisor
    %endif

    %if %{with_lxc}
%package daemon-lxc
Summary: Server side daemon & driver required to run LXC guests

        %if %{with_modular_daemons}
Requires: libvirt-daemon-common = %{version}-%{release}
Requires: libvirt-daemon-proxy = %{version}-%{release}
Recommends: libvirt-daemon = %{version}-%{release}
        %else
Requires: libvirt-daemon = %{version}-%{release}
        %endif
Requires: libvirt-daemon-driver-lxc = %{version}-%{release}
Requires: libvirt-daemon-driver-interface = %{version}-%{release}
Requires: libvirt-daemon-driver-network = %{version}-%{release}
Requires: libvirt-daemon-driver-nodedev = %{version}-%{release}
Requires: libvirt-daemon-driver-nwfilter = %{version}-%{release}
Requires: libvirt-daemon-driver-secret = %{version}-%{release}
Requires: libvirt-daemon-driver-storage = %{version}-%{release}

%description daemon-lxc
Server side daemon and driver required to manage the virtualization
capabilities of LXC
    %endif

    %if %{with_libxl}
%package daemon-xen
Summary: Server side daemon & driver required to run XEN guests

        %if %{with_modular_daemons}
Requires: libvirt-daemon-common = %{version}-%{release}
Requires: libvirt-daemon-lock = %{version}-%{release}
Requires: libvirt-daemon-plugin-lockd = %{version}-%{release}
Requires: libvirt-daemon-proxy = %{version}-%{release}
Recommends: libvirt-daemon = %{version}-%{release}
        %else
Requires: libvirt-daemon = %{version}-%{release}
        %endif
Requires: libvirt-daemon-driver-libxl = %{version}-%{release}
Requires: libvirt-daemon-driver-interface = %{version}-%{release}
Requires: libvirt-daemon-driver-network = %{version}-%{release}
Requires: libvirt-daemon-driver-nodedev = %{version}-%{release}
Requires: libvirt-daemon-driver-secret = %{version}-%{release}
Requires: libvirt-daemon-driver-storage = %{version}-%{release}
Requires: xen

%description daemon-xen
Server side daemon and driver required to manage the virtualization
capabilities of XEN
    %endif

    %if %{with_vbox}
%package daemon-vbox
Summary: Server side daemon & driver required to run VirtualBox guests

        %if %{with_modular_daemons}
Requires: libvirt-daemon-common = %{version}-%{release}
Requires: libvirt-daemon-proxy = %{version}-%{release}
Recommends: libvirt-daemon = %{version}-%{release}
        %else
Requires: libvirt-daemon = %{version}-%{release}
        %endif
Requires: libvirt-daemon-driver-vbox = %{version}-%{release}
Requires: libvirt-daemon-driver-interface = %{version}-%{release}
Requires: libvirt-daemon-driver-network = %{version}-%{release}
Requires: libvirt-daemon-driver-nodedev = %{version}-%{release}
Requires: libvirt-daemon-driver-nwfilter = %{version}-%{release}
Requires: libvirt-daemon-driver-secret = %{version}-%{release}
Requires: libvirt-daemon-driver-storage = %{version}-%{release}

%description daemon-vbox
Server side daemon and driver required to manage the virtualization
capabilities of VirtualBox
    %endif

    %if %{with_ch}
%package daemon-driver-ch
Summary: Cloud-Hypervisor driver plugin for libvirtd daemon
Requires: libvirt-daemon-common = %{version}-%{release}
Requires: libvirt-daemon-log = %{version}-%{release}
Requires: libvirt-libs = %{version}-%{release}

%description daemon-driver-ch
The ch driver plugin for the libvirtd daemon, providing
an implementation of the hypervisor driver APIs by
Cloud-Hypervisor
    %endif

%package client
Summary: Client side utilities of the libvirt library
Requires: libvirt-libs = %{version}-%{release}

Obsoletes: libvirt-bash-completion < 7.3.0

%description client
The client binaries needed to access the virtualization
capabilities of recent versions of Linux (and other OSes).

%package client-qemu
Summary: Additional client side utilities for QEMU
Requires: libvirt-libs = %{version}-%{release}
Requires: python3-libvirt >= 3.7.0
Requires: python3-cryptography
Requires: python3-lxml

%description client-qemu
The additional client binaries are used to interact
with some QEMU specific features of libvirt.

%package libs
Summary: Client side libraries
Requires: cyrus-sasl-gssapi

%description libs
Shared libraries for accessing the libvirt daemon.

    %if %{with_wireshark}
%package wireshark
Summary: Wireshark dissector plugin for libvirt RPC transactions
Requires: wireshark
Requires: libvirt-libs = %{version}-%{release}

%description wireshark
Wireshark dissector plugin for better analysis of libvirt RPC traffic.
    %endif

    %if %{with_lxc}
%package login-shell
Summary: Login shell for connecting users to an LXC container
Requires: libvirt-libs = %{version}-%{release}
        %if %{with_account_add}
Requires(pre): shadow-utils
        %endif

%description login-shell
Provides the set-uid virt-login-shell binary that is used to
connect a user to an LXC container when they login, by switching
namespaces.
    %endif

%package devel
Summary: Libraries, includes, etc. to compile with the libvirt library
Requires: libvirt-libs = %{version}-%{release}
Requires: pkgconfig

%description devel
Include header files & development libraries for the libvirt C library.

    %if %{with_sanlock}
%package daemon-plugin-sanlock
Summary: Sanlock lock manager plugin for QEMU driver
Requires: sanlock >= 2.4
Requires: augeas
Requires: libvirt-libs = %{version}-%{release}
Requires: libvirt-daemon-common = %{version}-%{release}
Obsoletes: libvirt-lock-sanlock < 9.1.0
Provides: libvirt-lock-sanlock = %{version}-%{release}

%description daemon-plugin-sanlock
Includes the Sanlock lock manager plugin for the QEMU
driver
    %endif

%package nss
Summary: Libvirt plugin for Name Service Switch
Requires: libvirt-daemon-driver-network = %{version}-%{release}

%description nss
Libvirt plugin for NSS for translating domain names into IP addresses.
%endif

%package ssh-proxy
Summary: Libvirt SSH proxy
Requires: libvirt-libs = %{version}-%{release}

%description ssh-proxy
Allows SSH into domains via VSOCK without need for network.

%if %{with_mingw32}
%package -n mingw32-libvirt
Summary: %{summary}
Obsoletes: mingw32-libvirt-static < 7.0.0
BuildArch: noarch

%description -n mingw32-libvirt
MinGW Windows libvirt virtualization library.

%{?mingw32_debug_package}
%endif

%if %{with_mingw64}
%package -n mingw64-libvirt
Summary: %{summary}
Obsoletes: mingw64-libvirt-static < 7.0.0
BuildArch: noarch

%description -n mingw64-libvirt
MinGW Windows libvirt virtualization library.

%{?mingw64_debug_package}
%endif

%prep
%oreon_sha256
%autosetup -S git_am

%build
    %define supported_platform 1

%if ! %{supported_platform}
echo "This RPM requires either Fedora >= %{min_fedora} or RHEL >= %{min_rhel}"
exit 1
%endif

%if %{with_libvirtd}
    %define arg_libvirtd -Dlibvirtd=enabled
%else
    %define arg_libvirtd -Dlibvirtd=disabled
%endif

%if %{with_qemu}
    %define arg_qemu -Ddriver_qemu=enabled
%else
    %define arg_qemu -Ddriver_qemu=disabled
%endif

%if %{with_openvz}
    %define arg_openvz -Ddriver_openvz=enabled
%else
    %define arg_openvz -Ddriver_openvz=disabled
%endif

%if %{with_lxc}
    %define arg_lxc -Ddriver_lxc=enabled
    %define arg_login_shell -Dlogin_shell=enabled
%else
    %define arg_lxc -Ddriver_lxc=disabled
    %define arg_login_shell -Dlogin_shell=disabled
%endif

%if %{with_vbox}
    %define arg_vbox -Ddriver_vbox=enabled
%else
    %define arg_vbox -Ddriver_vbox=disabled
%endif

%if %{with_libxl}
    %define arg_libxl -Ddriver_libxl=enabled
%else
    %define arg_libxl -Ddriver_libxl=disabled
%endif

%if %{with_esx}
    %define arg_esx -Ddriver_esx=enabled
%else
    %define arg_esx -Ddriver_esx=disabled
%endif

%if %{with_esx} || %{with_ch}
    %define arg_curl -Dcurl=enabled
%else
    %define arg_curl -Dcurl=disabled
%endif

%if %{with_hyperv}
    %define arg_hyperv -Ddriver_hyperv=enabled -Dopenwsman=enabled
%else
    %define arg_hyperv -Ddriver_hyperv=disabled -Dopenwsman=disabled
%endif

%if %{with_vmware}
    %define arg_vmware -Ddriver_vmware=enabled
%else
    %define arg_vmware -Ddriver_vmware=disabled
%endif

%if %{with_ch}
    %define arg_ch -Ddriver_ch=enabled
%else
    %define arg_ch -Ddriver_ch=disabled
%endif

%if %{with_storage_gluster}
    %define arg_storage_gluster -Dstorage_gluster=enabled -Dglusterfs=enabled
%else
    %define arg_storage_gluster -Dstorage_gluster=disabled -Dglusterfs=disabled
%endif

%if %{with_storage_zfs}
    %define arg_storage_zfs -Dstorage_zfs=enabled
%else
    %define arg_storage_zfs -Dstorage_zfs=disabled
%endif

%if %{with_numactl}
    %define arg_numactl -Dnumactl=enabled
%else
    %define arg_numactl -Dnumactl=disabled
%endif

%if %{with_numad}
    %define arg_numad -Dnumad=enabled
%else
    %define arg_numad -Dnumad=disabled
%endif

%if %{with_nbdkit}
    %define arg_nbdkit -Dnbdkit=enabled
%else
    %define arg_nbdkit -Dnbdkit=disabled
%endif

%if %{with_nbdkit_config_default}
    %define arg_nbdkit_config_default -Dnbdkit_config_default=enabled
%else
    %define arg_nbdkit_config_default -Dnbdkit_config_default=disabled
%endif

%if %{with_fuse}
    %define arg_fuse -Dfuse=enabled
%else
    %define arg_fuse -Dfuse=disabled
%endif

%if %{with_sanlock}
    %define arg_sanlock -Dsanlock=enabled
%else
    %define arg_sanlock -Dsanlock=disabled
%endif

%if %{with_firewalld_zone}
    %define arg_firewalld_zone -Dfirewalld_zone=enabled
%else
    %define arg_firewalld_zone -Dfirewalld_zone=disabled
%endif

%if %{with_netcf}
    %define arg_netcf -Dnetcf=enabled
%else
    %define arg_netcf -Dnetcf=disabled
%endif

%if %{with_wireshark}
    %define arg_wireshark -Dwireshark_dissector=enabled
%else
    %define arg_wireshark -Dwireshark_dissector=disabled
%endif

%if %{with_storage_iscsi_direct}
    %define arg_storage_iscsi_direct -Dstorage_iscsi_direct=enabled -Dlibiscsi=enabled
%else
    %define arg_storage_iscsi_direct -Dstorage_iscsi_direct=disabled -Dlibiscsi=disabled
%endif

%if %{with_libssh}
    %define arg_libssh -Dlibssh=enabled
%else
    %define arg_libssh -Dlibssh=disabled
%endif

%if %{with_libssh2}
    %define arg_libssh2 -Dlibssh2=enabled
%else
    %define arg_libssh2 -Dlibssh2=disabled
%endif

%if %{with_modular_daemons}
    %define arg_remote_mode -Dremote_default_mode=direct
%else
    %define arg_remote_mode -Dremote_default_mode=legacy
%endif

%define when  %(date +"%%F-%%T")
%define where %(hostname)
%define who   %{?packager}%{!?packager:Unknown}
%define arg_packager -Dpackager="%{who}, %{when}, %{where}"
%define arg_packager_version -Dpackager_version="%{release}"
%define arg_selinux_mount -Dselinux_mount="/sys/fs/selinux"

export SOURCE_DATE_EPOCH=$(stat --printf='%Y' %{_specdir}/libvirt.spec)

%if %{with_native}
%meson \
           -Drunstatedir=%{_rundir} \
           -Dinitconfdir=%{_sysconfdir}/sysconfig \
           -Dunitdir=%{_unitdir} \
           -Dsysusersdir=%{_sysusersdir} \
           %{?arg_qemu} \
           %{?arg_openvz} \
           %{?arg_lxc} \
           %{?arg_vbox} \
           %{?arg_libxl} \
           -Dsasl=enabled \
           -Dpolkit=enabled \
           -Ddriver_libvirtd=enabled \
           %{?arg_libvirtd} \
           -Ddriver_remote=enabled \
           -Ddriver_test=enabled \
           %{?arg_esx} \
           %{?arg_curl} \
           %{?arg_hyperv} \
           %{?arg_vmware} \
           %{?arg_ch} \
           -Ddriver_vz=disabled \
           -Ddriver_bhyve=disabled \
           %{?arg_remote_mode} \
           -Ddriver_interface=enabled \
           -Ddriver_network=enabled \
           -Ddriver_nodedev=enabled \
           -Ddriver_nwfilter=enabled \
           -Ddriver_secret=enabled \
           -Ddriver_storage=enabled \
           -Dstorage_fs=enabled \
           -Dstorage_lvm=enabled \
           -Dstorage_iscsi=enabled \
           %{?arg_storage_iscsi_direct} \
           -Dstorage_scsi=enabled \
           -Dstorage_disk=enabled \
           -Dstorage_mpath=enabled \
           -Dstorage_rbd=disabled \
           %{?arg_storage_gluster} \
           %{?arg_storage_zfs} \
           -Dstorage_vstorage=disabled \
           %{?arg_numactl} \
           %{?arg_numad} \
           -Dcapng=enabled \
           %{?arg_fuse} \
           %{?arg_netcf} \
           -Dnls=enabled \
           -Dselinux=enabled \
           %{?arg_selinux_mount} \
           -Dapparmor=disabled \
           -Dapparmor_profiles=disabled \
           -Dsecdriver_apparmor=disabled \
           -Dudev=enabled \
           -Djson_c=enabled \
           %{?arg_sanlock} \
           -Dlibpcap=enabled \
           %{?arg_nbdkit} \
           %{?arg_nbdkit_config_default} \
           -Dlibnl=enabled \
           -Daudit=enabled \
           -Ddtrace=enabled \
           -Dfirewalld=enabled \
           %{?arg_firewalld_zone} \
           %{?arg_wireshark} \
           %{?arg_libssh} \
           %{?arg_libssh2} \
           -Dpm_utils=disabled \
           -Dnss=enabled \
           %{arg_packager} \
           %{arg_packager_version} \
           -Dqemu_user=%{qemu_user} \
           -Dqemu_group=%{qemu_group} \
           -Dqemu_moddir=%{qemu_moddir} \
           -Dqemu_datadir=%{qemu_datadir} \
           -Dtls_priority=%{tls_priority} \
           -Dsysctl_config=enabled \
           -Dssh_proxy=enabled \
           %{?enable_werror} \
           -Dexpensive_tests=enabled \
           -Dinit_script=systemd \
           -Dfirewall_backend_priority=%{firewall_backend_priority} \
           -Ddocs=enabled \
           -Dtests=enabled \
           -Drpath=disabled \
           %{?arg_login_shell}

%meson_build
%endif

%if %{with_mingw32} || %{with_mingw64}
%mingw_meson \
  --auto-features=enabled \
  -Ddriver_remote=enabled \
  -Ddriver_test=enabled \
  -Ddriver_esx=enabled \
  -Dcurl=enabled \
  -Ddocs=enabled \
  -Dapparmor=disabled \
  -Dapparmor_profiles=disabled \
  -Dattr=disabled \
  -Daudit=disabled \
  -Dbash_completion=disabled \
  -Dblkid=disabled \
  -Dcapng=disabled \
  -Ddriver_bhyve=disabled \
  -Ddriver_ch=disabled \
  -Ddriver_hyperv=disabled \
  -Ddriver_interface=disabled \
  -Ddriver_libvirtd=disabled \
  -Ddriver_libxl=disabled \
  -Ddriver_lxc=disabled \
  -Ddriver_network=disabled \
  -Ddriver_nodedev=disabled \
  -Ddriver_nwfilter=disabled \
  -Ddriver_openvz=disabled \
  -Ddriver_qemu=disabled \
  -Ddriver_secret=disabled \
  -Ddriver_storage=disabled \
  -Ddriver_vbox=disabled \
  -Ddriver_vmware=disabled \
  -Ddriver_vz=disabled \
  -Ddtrace=disabled \
  -Dexpensive_tests=disabled \
  -Dfirewalld=disabled \
  -Dfirewalld_zone=disabled \
  -Dfuse=disabled \
  -Dglusterfs=disabled \
  -Dhost_validate=disabled \
  -Djson_c=disabled \
  -Dlibiscsi=disabled \
  -Dnbdkit=disabled \
  -Dnbdkit_config_default=disabled \
  -Dlibnl=disabled \
  -Dlibpcap=disabled \
  -Dlibssh2=disabled \
  -Dlibssh=disabled \
  -Dlogin_shell=disabled \
  -Dnetcf=disabled \
  -Dnls=enabled \
  -Dnss=disabled \
  -Dnumactl=disabled \
  -Dnumad=disabled \
  -Dopenwsman=disabled \
  -Dpciaccess=disabled \
  -Dpm_utils=disabled \
  -Dpolkit=disabled \
  -Dreadline=disabled \
  -Drpath=disabled \
  -Dsanlock=disabled \
  -Dsasl=disabled \
  -Dsecdriver_apparmor=disabled \
  -Dsecdriver_selinux=disabled \
  -Dselinux=disabled \
  -Dstorage_dir=disabled \
  -Dstorage_disk=disabled \
  -Dstorage_fs=disabled \
  -Dstorage_gluster=disabled \
  -Dstorage_iscsi_direct=disabled \
  -Dstorage_iscsi=disabled \
  -Dstorage_lvm=disabled \
  -Dstorage_mpath=disabled \
  -Dstorage_rbd=disabled \
  -Dstorage_scsi=disabled \
  -Dstorage_vstorage=disabled \
  -Dstorage_zfs=disabled \
  -Dsysctl_config=disabled \
  -Dssh_proxy=disabled \
  -Dtests=disabled \
  -Dudev=disabled \
  -Dwireshark_dissector=disabled \
  %{?enable_werror}
%mingw_ninja
%endif

%install
rm -fr %{buildroot}

export SOURCE_DATE_EPOCH=$(stat --printf='%Y' %{_specdir}/libvirt.spec)

%if %{with_native}
%meson_install

install -d -m 0755 $RPM_BUILD_ROOT%{_datadir}/libvirt/networks/
cp $RPM_BUILD_ROOT%{_sysconfdir}/libvirt/qemu/networks/default.xml \
   $RPM_BUILD_ROOT%{_datadir}/libvirt/networks/default.xml
chmod 0600 $RPM_BUILD_ROOT%{_sysconfdir}/libvirt/qemu/networks/default.xml

install -d -m 0755 $RPM_BUILD_ROOT%{_datadir}/libvirt/nwfilter/
cp -a $RPM_BUILD_ROOT%{_sysconfdir}/libvirt/nwfilter/*.xml \
    $RPM_BUILD_ROOT%{_datadir}/libvirt/nwfilter/
chmod 600 $RPM_BUILD_ROOT%{_sysconfdir}/libvirt/nwfilter/*.xml

    %if ! %{with_qemu}
rm -f $RPM_BUILD_ROOT%{_datadir}/augeas/lenses/libvirtd_qemu.aug
rm -f $RPM_BUILD_ROOT%{_datadir}/augeas/lenses/tests/test_libvirtd_qemu.aug
rm -f $RPM_BUILD_ROOT%{_sysusersdir}/libvirt-qemu.conf
    %endif

    %if ! %{with_sanlock}
rm -f $RPM_BUILD_ROOT%{_datadir}/augeas/lenses/libvirt_sanlock.aug
rm -f $RPM_BUILD_ROOT%{_datadir}/augeas/lenses/tests/test_libvirt_sanlock.aug
    %endif

    %if ! %{with_lxc}
rm -f $RPM_BUILD_ROOT%{_datadir}/augeas/lenses/libvirtd_lxc.aug
rm -f $RPM_BUILD_ROOT%{_datadir}/augeas/lenses/tests/test_libvirtd_lxc.aug
    %endif

    %if ! %{with_qemu}
rm -rf $RPM_BUILD_ROOT%{_sysconfdir}/libvirt/qemu.conf
rm -rf $RPM_BUILD_ROOT%{_sysconfdir}/logrotate.d/libvirtd.qemu
    %endif
    %if ! %{with_lxc}
rm -rf $RPM_BUILD_ROOT%{_sysconfdir}/libvirt/lxc.conf
rm -rf $RPM_BUILD_ROOT%{_sysconfdir}/logrotate.d/libvirtd.lxc
    %endif
    %if ! %{with_libxl}
rm -rf $RPM_BUILD_ROOT%{_sysconfdir}/libvirt/libxl.conf
rm -rf $RPM_BUILD_ROOT%{_sysconfdir}/logrotate.d/libvirtd.libxl
rm -f $RPM_BUILD_ROOT%{_datadir}/augeas/lenses/libvirtd_libxl.aug
rm -f $RPM_BUILD_ROOT%{_datadir}/augeas/lenses/tests/test_libvirtd_libxl.aug
    %endif
    %if ! %{with_ch}
rm -f $RPM_BUILD_ROOT%{_datadir}/augeas/lenses/libvirtd_ch.aug
rm -f $RPM_BUILD_ROOT%{_datadir}/augeas/lenses/tests/test_libvirtd_ch.aug
    %endif

mv $RPM_BUILD_ROOT%{_datadir}/doc/libvirt libvirt-docs

    %ifarch %{arches_systemtap_64bit}
mv $RPM_BUILD_ROOT%{_datadir}/systemtap/tapset/libvirt_probes.stp \
   $RPM_BUILD_ROOT%{_datadir}/systemtap/tapset/libvirt_probes-64.stp

        %if %{with_qemu}
mv $RPM_BUILD_ROOT%{_datadir}/systemtap/tapset/libvirt_qemu_probes.stp \
   $RPM_BUILD_ROOT%{_datadir}/systemtap/tapset/libvirt_qemu_probes-64.stp
        %endif
    %endif
%endif

%if %{with_mingw32} || %{with_mingw64}
%mingw_ninja_install
%endif

%if %{with_mingw32}
rm -rf $RPM_BUILD_ROOT%{mingw32_sysconfdir}/libvirt/nwfilter
rm -rf $RPM_BUILD_ROOT%{mingw32_datadir}/doc/*
rm -rf $RPM_BUILD_ROOT%{mingw32_datadir}/gtk-doc/*
rm -rf $RPM_BUILD_ROOT%{mingw32_libexecdir}/libvirt_iohelper.exe
rm -rf $RPM_BUILD_ROOT%{mingw32_libexecdir}/libvirt-guests.sh
%endif

%if %{with_mingw64}
rm -rf $RPM_BUILD_ROOT%{mingw64_sysconfdir}/libvirt/nwfilter
rm -rf $RPM_BUILD_ROOT%{mingw64_datadir}/doc/*
rm -rf $RPM_BUILD_ROOT%{mingw64_datadir}/gtk-doc/*
rm -rf $RPM_BUILD_ROOT%{mingw64_libexecdir}/libvirt_iohelper.exe
rm -rf $RPM_BUILD_ROOT%{mingw64_libexecdir}/libvirt-guests.sh
%endif

%if %{with_mingw32} || %{with_mingw64}
%mingw_debug_install_post


%endif
oreon_split_args=(
  "nodevel"
  "skip:%{_sysconfdir}/libvirt/qemu/networks/default.xml"
  "skip:%{_sysconfdir}/libvirt/qemu/networks/autostart/default.xml"
  "skip:%{_sysconfdir}/libvirt/nwfilter/*.xml"
  "config:%{_sysconfdir}/libvirt/libvirtd.conf"
  "config:%{_prefix}/lib/sysctl.d/60-libvirtd.conf"
  "config:%{_sysconfdir}/logrotate.d/libvirtd"
  "config:%{_sysconfdir}/sasl2/libvirt.conf"
  "config:%{_sysconfdir}/libvirt/virtlockd.conf"
  "config:%{_sysconfdir}/logrotate.d/virtlockd"
  "config:%{_sysconfdir}/libvirt/virtlogd.conf"
  "config:%{_sysconfdir}/logrotate.d/virtlogd"
  "config:%{_sysconfdir}/libvirt/virtproxyd.conf"
  "config:%{_sysconfdir}/logrotate.d/virtproxyd"
  "config:%{_sysconfdir}/libvirt/virtinterfaced.conf"
  "config:%{_sysconfdir}/logrotate.d/virtinterfaced"
  "config:%{_sysconfdir}/libvirt/virtnetworkd.conf"
  "config:%{_sysconfdir}/libvirt/network.conf"
  "config:%{_sysconfdir}/logrotate.d/virtnetworkd"
  "config:%{_sysconfdir}/libvirt/virtnodedevd.conf"
  "config:%{_sysconfdir}/logrotate.d/virtnodedevd"
  "config:%{_sysconfdir}/libvirt/virtnwfilterd.conf"
  "config:%{_sysconfdir}/libvirt/nwfilter.conf"
  "config:%{_sysconfdir}/logrotate.d/virtnwfilterd"
  "config:%{_sysconfdir}/libvirt/virtsecretd.conf"
  "config:%{_sysconfdir}/libvirt/secret.conf"
  "config:%{_sysconfdir}/logrotate.d/virtsecretd"
  "config:%{_sysconfdir}/libvirt/virtstoraged.conf"
  "config:%{_sysconfdir}/logrotate.d/virtstoraged"
  "config:%{_sysconfdir}/libvirt/virtqemud.conf"
  "config:%{_sysconfdir}/logrotate.d/virtqemud"
  "config:%{_sysconfdir}/libvirt/qemu.conf"
  "config:%{_sysconfdir}/libvirt/qemu-lockd.conf"
  "config:%{_sysconfdir}/logrotate.d/libvirtd.qemu"
  "config:%{_sysconfdir}/libvirt/virtlxcd.conf"
  "config:%{_sysconfdir}/logrotate.d/virtlxcd"
  "config:%{_sysconfdir}/libvirt/lxc.conf"
  "config:%{_sysconfdir}/logrotate.d/libvirtd.lxc"
  "config:%{_sysconfdir}/libvirt/virtxend.conf"
  "config:%{_sysconfdir}/logrotate.d/virtxend"
  "config:%{_sysconfdir}/libvirt/libxl.conf"
  "config:%{_sysconfdir}/logrotate.d/libvirtd.libxl"
  "config:%{_sysconfdir}/libvirt/libxl-lockd.conf"
  "config:%{_sysconfdir}/libvirt/virtvboxd.conf"
  "config:%{_sysconfdir}/logrotate.d/virtvboxd"
  "config:%{_sysconfdir}/libvirt/qemu-sanlock.conf"
  "config:%{_sysconfdir}/libvirt/libxl-sanlock.conf"
  "config:%{_sysconfdir}/logrotate.d/virtchd"
  "config:%{_sysconfdir}/libvirt/virtchd.conf"
  "config:%{_sysconfdir}/libvirt/ch.conf"
  "config:%{_sysconfdir}/libvirt/libvirt.conf"
  "config:%{_sysconfdir}/libvirt/libvirt-admin.conf"
  "config:%{_sysconfdir}/ssh/ssh_config.d/30-libvirt-ssh-proxy.conf"
  "config:%{_sysconfdir}/libvirt/virt-login-shell.conf"
  "config:%{mingw32_sysconfdir}/libvirt/libvirt.conf"
  "config:%{mingw32_sysconfdir}/libvirt/libvirt-admin.conf"
  "config:%{mingw64_sysconfdir}/libvirt/libvirt.conf"
  "config:%{mingw64_sysconfdir}/libvirt/libvirt-admin.conf"
  "attr(0755,root,root):%{_sbindir}/libvirtd"
  "attr(0755,root,root):%{_libexecdir}/libvirt_iohelper"
  "attr(0755,root,root):%{_bindir}/virt-ssh-helper"
  "attr(0755,root,root):%{_libexecdir}/libvirt-guests.sh"
  "attr(0755,root,root):%{_sbindir}/virtlockd"
  "attr(0755,root,root):%{_libdir}/libvirt/lock-driver/lockd.so"
  "attr(0755,root,root):%{_sbindir}/virtlogd"
  "attr(0755,root,root):%{_sbindir}/virtproxyd"
  "attr(0755,root,root):%{_sbindir}/virtinterfaced"
  "attr(0755,root,root):%{_sbindir}/virtnetworkd"
  "attr(0755,root,root):%{_libexecdir}/libvirt_leaseshelper"
  "attr(0755,root,root):%{_sbindir}/virtnodedevd"
  "attr(0755,root,root):%{_sbindir}/virtnwfilterd"
  "attr(0755,root,root):%{_sbindir}/virtsecretd"
  "attr(0755,root,root):%{_sbindir}/virtstoraged"
  "attr(0755,root,root):%{_libexecdir}/libvirt_parthelper"
  "attr(0755,root,root):%{_sbindir}/virtqemud"
  "attr(0755,root,root):%{_sbindir}/virtlxcd"
  "attr(0755,root,root):%{_libexecdir}/libvirt_lxc"
  "attr(0755,root,root):%{_sbindir}/virtxend"
  "attr(0755,root,root):%{_sbindir}/virtvboxd"
  "attr(0755,root,root):%{_libdir}/libvirt/lock-driver/sanlock.so"
  "attr(0755,root,root):%{_libexecdir}/libvirt_sanlock_helper"
  "attr(0755,root,root):%{_sbindir}/virtchd"
  "attr(4750,root,virtlogin):%{_bindir}/virt-login-shell"
  "opt:daemon:%{_unitdir}/libvirtd.service"
  "opt:daemon:%{_unitdir}/libvirtd.socket"
  "opt:daemon:%{_unitdir}/libvirtd-ro.socket"
  "opt:daemon:%{_unitdir}/libvirtd-admin.socket"
  "opt:daemon:%{_unitdir}/libvirtd-tcp.socket"
  "opt:daemon:%{_unitdir}/libvirtd-tls.socket"
  "opt:daemon:%{_sysconfdir}/libvirt/libvirtd.conf"
  "opt:daemon:%{_prefix}/lib/sysctl.d/60-libvirtd.conf"
  "opt:daemon:%{_sysconfdir}/logrotate.d/libvirtd"
  "opt:daemon:%{_datadir}/augeas/lenses/libvirtd.aug"
  "opt:daemon:%{_datadir}/augeas/lenses/tests/test_libvirtd.aug"
  "opt:daemon:%{_sbindir}/libvirtd"
  "opt:daemon:%{_mandir}/man8/libvirtd.8*"
  "opt:daemon-common:%{_unitdir}/virt-guest-shutdown.target"
  "opt:daemon-common:%{_unitdir}/libvirt-guests.service"
  "opt:daemon-common:%{_sysconfdir}/sasl2/libvirt.conf"
  "opt:daemon-common:%{_datadir}/polkit-1/actions/org.libvirt.unix.policy"
  "opt:daemon-common:%{_datadir}/polkit-1/actions/org.libvirt.api.policy"
  "opt:daemon-common:%{_datadir}/polkit-1/rules.d/50-libvirt.rules"
  "opt:daemon-common:%{_sysusersdir}/libvirt.conf"
  "opt:daemon-common:%{_libexecdir}/libvirt_iohelper"
  "opt:daemon-common:%{_bindir}/virt-ssh-helper"
  "opt:daemon-common:%{_libexecdir}/libvirt-guests.sh"
  "opt:daemon-common:%{_mandir}/man1/virt-admin.1*"
  "opt:daemon-common:%{_mandir}/man1/virt-host-validate.1*"
  "opt:daemon-common:%{_mandir}/man8/virt-ssh-helper.8*"
  "opt:daemon-common:%{_mandir}/man8/libvirt-guests.8*"
  "opt:daemon-common:%{_bindir}/virt-host-validate"
  "opt:daemon-common:%{_bindir}/virt-admin"
  "opt:daemon-common:%{_datadir}/bash-completion/completions/virt-admin"
  "opt:daemon-lock:%{_unitdir}/virtlockd.service"
  "opt:daemon-lock:%{_unitdir}/virtlockd.socket"
  "opt:daemon-lock:%{_unitdir}/virtlockd-admin.socket"
  "opt:daemon-lock:%{_sysconfdir}/libvirt/virtlockd.conf"
  "opt:daemon-lock:%{_datadir}/augeas/lenses/virtlockd.aug"
  "opt:daemon-lock:%{_datadir}/augeas/lenses/tests/test_virtlockd.aug"
  "opt:daemon-lock:%{_datadir}/augeas/lenses/libvirt_lockd.aug"
  "opt:daemon-lock:%{_datadir}/augeas/lenses/tests/test_libvirt_lockd.aug"
  "opt:daemon-lock:%{_sbindir}/virtlockd"
  "opt:daemon-lock:%{_sysconfdir}/logrotate.d/virtlockd"
  "opt:daemon-lock:%{_mandir}/man8/virtlockd.8*"
  "opt:daemon-plugin-lockd:%{_libdir}/libvirt/lock-driver/lockd.so"
  "opt:daemon-log:%{_unitdir}/virtlogd.service"
  "opt:daemon-log:%{_unitdir}/virtlogd.socket"
  "opt:daemon-log:%{_unitdir}/virtlogd-admin.socket"
  "opt:daemon-log:%{_sysconfdir}/libvirt/virtlogd.conf"
  "opt:daemon-log:%{_datadir}/augeas/lenses/virtlogd.aug"
  "opt:daemon-log:%{_datadir}/augeas/lenses/tests/test_virtlogd.aug"
  "opt:daemon-log:%{_sbindir}/virtlogd"
  "opt:daemon-log:%{_sysconfdir}/logrotate.d/virtlogd"
  "opt:daemon-log:%{_mandir}/man8/virtlogd.8*"
  "opt:daemon-proxy:%{_unitdir}/virtproxyd.service"
  "opt:daemon-proxy:%{_unitdir}/virtproxyd.socket"
  "opt:daemon-proxy:%{_unitdir}/virtproxyd-ro.socket"
  "opt:daemon-proxy:%{_unitdir}/virtproxyd-admin.socket"
  "opt:daemon-proxy:%{_unitdir}/virtproxyd-tcp.socket"
  "opt:daemon-proxy:%{_unitdir}/virtproxyd-tls.socket"
  "opt:daemon-proxy:%{_sysconfdir}/libvirt/virtproxyd.conf"
  "opt:daemon-proxy:%{_datadir}/augeas/lenses/virtproxyd.aug"
  "opt:daemon-proxy:%{_datadir}/augeas/lenses/tests/test_virtproxyd.aug"
  "opt:daemon-proxy:%{_sbindir}/virtproxyd"
  "opt:daemon-proxy:%{_sysconfdir}/logrotate.d/virtproxyd"
  "opt:daemon-proxy:%{_mandir}/man8/virtproxyd.8*"
  "opt:daemon-config-network:%{_datadir}/libvirt/networks/default.xml"
  "opt:daemon-config-nwfilter:%{_datadir}/libvirt/nwfilter/*.xml"
  "opt:daemon-driver-interface:%{_sysconfdir}/libvirt/virtinterfaced.conf"
  "opt:daemon-driver-interface:%{_datadir}/augeas/lenses/virtinterfaced.aug"
  "opt:daemon-driver-interface:%{_datadir}/augeas/lenses/tests/test_virtinterfaced.aug"
  "opt:daemon-driver-interface:%{_unitdir}/virtinterfaced.service"
  "opt:daemon-driver-interface:%{_unitdir}/virtinterfaced.socket"
  "opt:daemon-driver-interface:%{_unitdir}/virtinterfaced-ro.socket"
  "opt:daemon-driver-interface:%{_unitdir}/virtinterfaced-admin.socket"
  "opt:daemon-driver-interface:%{_sbindir}/virtinterfaced"
  "opt:daemon-driver-interface:%{_sysconfdir}/logrotate.d/virtinterfaced"
  "opt:daemon-driver-interface:%{_libdir}/libvirt/connection-driver/libvirt_driver_interface.so"
  "opt:daemon-driver-interface:%{_mandir}/man8/virtinterfaced.8*"
  "opt:daemon-driver-network:%{_sysconfdir}/libvirt/virtnetworkd.conf"
  "opt:daemon-driver-network:%{_datadir}/augeas/lenses/virtnetworkd.aug"
  "opt:daemon-driver-network:%{_datadir}/augeas/lenses/tests/test_virtnetworkd.aug"
  "opt:daemon-driver-network:%{_sysconfdir}/libvirt/network.conf"
  "opt:daemon-driver-network:%{_datadir}/augeas/lenses/libvirtd_network.aug"
  "opt:daemon-driver-network:%{_datadir}/augeas/lenses/tests/test_libvirtd_network.aug"
  "opt:daemon-driver-network:%{_unitdir}/virtnetworkd.service"
  "opt:daemon-driver-network:%{_unitdir}/virtnetworkd.socket"
  "opt:daemon-driver-network:%{_unitdir}/virtnetworkd-ro.socket"
  "opt:daemon-driver-network:%{_unitdir}/virtnetworkd-admin.socket"
  "opt:daemon-driver-network:%{_sbindir}/virtnetworkd"
  "opt:daemon-driver-network:%{_sysconfdir}/logrotate.d/virtnetworkd"
  "opt:daemon-driver-network:%{_libexecdir}/libvirt_leaseshelper"
  "opt:daemon-driver-network:%{_libdir}/libvirt/connection-driver/libvirt_driver_network.so"
  "opt:daemon-driver-network:%{_mandir}/man8/virtnetworkd.8*"
  "opt:daemon-driver-network:%{_prefix}/lib/firewalld/zones/libvirt.xml"
  "opt:daemon-driver-network:%{_prefix}/lib/firewalld/zones/libvirt-routed.xml"
  "opt:daemon-driver-network:%{_prefix}/lib/firewalld/policies/libvirt-routed-in.xml"
  "opt:daemon-driver-network:%{_prefix}/lib/firewalld/policies/libvirt-routed-out.xml"
  "opt:daemon-driver-network:%{_prefix}/lib/firewalld/policies/libvirt-to-host.xml"
  "opt:daemon-driver-nodedev:%{_sysconfdir}/libvirt/virtnodedevd.conf"
  "opt:daemon-driver-nodedev:%{_datadir}/augeas/lenses/virtnodedevd.aug"
  "opt:daemon-driver-nodedev:%{_datadir}/augeas/lenses/tests/test_virtnodedevd.aug"
  "opt:daemon-driver-nodedev:%{_unitdir}/virtnodedevd.service"
  "opt:daemon-driver-nodedev:%{_unitdir}/virtnodedevd.socket"
  "opt:daemon-driver-nodedev:%{_unitdir}/virtnodedevd-ro.socket"
  "opt:daemon-driver-nodedev:%{_unitdir}/virtnodedevd-admin.socket"
  "opt:daemon-driver-nodedev:%{_sbindir}/virtnodedevd"
  "opt:daemon-driver-nodedev:%{_sysconfdir}/logrotate.d/virtnodedevd"
  "opt:daemon-driver-nodedev:%{_libdir}/libvirt/connection-driver/libvirt_driver_nodedev.so"
  "opt:daemon-driver-nodedev:%{_mandir}/man8/virtnodedevd.8*"
  "opt:daemon-driver-nwfilter:%{_sysconfdir}/libvirt/virtnwfilterd.conf"
  "opt:daemon-driver-nwfilter:%{_datadir}/augeas/lenses/virtnwfilterd.aug"
  "opt:daemon-driver-nwfilter:%{_datadir}/augeas/lenses/tests/test_virtnwfilterd.aug"
  "opt:daemon-driver-nwfilter:%{_sysconfdir}/libvirt/nwfilter.conf"
  "opt:daemon-driver-nwfilter:%{_datadir}/augeas/lenses/libvirtd_nwfilter.aug"
  "opt:daemon-driver-nwfilter:%{_datadir}/augeas/lenses/tests/test_libvirtd_nwfilter.aug"
  "opt:daemon-driver-nwfilter:%{_unitdir}/virtnwfilterd.service"
  "opt:daemon-driver-nwfilter:%{_unitdir}/virtnwfilterd.socket"
  "opt:daemon-driver-nwfilter:%{_unitdir}/virtnwfilterd-ro.socket"
  "opt:daemon-driver-nwfilter:%{_unitdir}/virtnwfilterd-admin.socket"
  "opt:daemon-driver-nwfilter:%{_sbindir}/virtnwfilterd"
  "opt:daemon-driver-nwfilter:%{_sysconfdir}/logrotate.d/virtnwfilterd"
  "opt:daemon-driver-nwfilter:%{_libdir}/libvirt/connection-driver/libvirt_driver_nwfilter.so"
  "opt:daemon-driver-nwfilter:%{_mandir}/man8/virtnwfilterd.8*"
  "opt:daemon-driver-secret:%{_sysconfdir}/libvirt/virtsecretd.conf"
  "opt:daemon-driver-secret:%{_datadir}/augeas/lenses/virtsecretd.aug"
  "opt:daemon-driver-secret:%{_datadir}/augeas/lenses/tests/test_virtsecretd.aug"
  "opt:daemon-driver-secret:%{_datadir}/augeas/lenses/libvirt_secrets.aug"
  "opt:daemon-driver-secret:%{_datadir}/augeas/lenses/tests/test_libvirt_secrets.aug"
  "opt:daemon-driver-secret:%{_sysconfdir}/libvirt/secret.conf"
  "opt:daemon-driver-secret:%{_unitdir}/virtsecretd.service"
  "opt:daemon-driver-secret:%{_unitdir}/virt-secret-init-encryption.service"
  "opt:daemon-driver-secret:%{_unitdir}/virtsecretd.socket"
  "opt:daemon-driver-secret:%{_unitdir}/virtsecretd-ro.socket"
  "opt:daemon-driver-secret:%{_unitdir}/virtsecretd-admin.socket"
  "opt:daemon-driver-secret:%{_unitdir}/libvirtd.service.d/10-secret.conf"
  "opt:daemon-driver-secret:%{_sbindir}/virtsecretd"
  "opt:daemon-driver-secret:%{_sysconfdir}/logrotate.d/virtsecretd"
  "opt:daemon-driver-secret:%{_libdir}/libvirt/connection-driver/libvirt_driver_secret.so"
  "opt:daemon-driver-secret:%{_mandir}/man8/virtsecretd.8*"
  "opt:daemon-driver-storage-core:%{_sysconfdir}/libvirt/virtstoraged.conf"
  "opt:daemon-driver-storage-core:%{_datadir}/augeas/lenses/virtstoraged.aug"
  "opt:daemon-driver-storage-core:%{_datadir}/augeas/lenses/tests/test_virtstoraged.aug"
  "opt:daemon-driver-storage-core:%{_unitdir}/virtstoraged.service"
  "opt:daemon-driver-storage-core:%{_unitdir}/virtstoraged.socket"
  "opt:daemon-driver-storage-core:%{_unitdir}/virtstoraged-ro.socket"
  "opt:daemon-driver-storage-core:%{_unitdir}/virtstoraged-admin.socket"
  "opt:daemon-driver-storage-core:%{_sbindir}/virtstoraged"
  "opt:daemon-driver-storage-core:%{_sysconfdir}/logrotate.d/virtstoraged"
  "opt:daemon-driver-storage-core:%{_libexecdir}/libvirt_parthelper"
  "opt:daemon-driver-storage-core:%{_libdir}/libvirt/connection-driver/libvirt_driver_storage.so"
  "opt:daemon-driver-storage-core:%{_libdir}/libvirt/storage-backend/libvirt_storage_backend_fs.so"
  "opt:daemon-driver-storage-core:%{_mandir}/man8/virtstoraged.8*"
  "opt:daemon-driver-storage-disk:%{_libdir}/libvirt/storage-backend/libvirt_storage_backend_disk.so"
  "opt:daemon-driver-storage-logical:%{_libdir}/libvirt/storage-backend/libvirt_storage_backend_logical.so"
  "opt:daemon-driver-storage-scsi:%{_libdir}/libvirt/storage-backend/libvirt_storage_backend_scsi.so"
  "opt:daemon-driver-storage-iscsi:%{_libdir}/libvirt/storage-backend/libvirt_storage_backend_iscsi.so"
  "opt:daemon-driver-storage-iscsi-direct:%{_libdir}/libvirt/storage-backend/libvirt_storage_backend_iscsi-direct.so"
  "opt:daemon-driver-storage-mpath:%{_libdir}/libvirt/storage-backend/libvirt_storage_backend_mpath.so"
  "opt:daemon-driver-storage-gluster:%{_libdir}/libvirt/storage-backend/libvirt_storage_backend_gluster.so"
  "opt:daemon-driver-storage-gluster:%{_libdir}/libvirt/storage-file/libvirt_storage_file_gluster.so"
  "opt:daemon-driver-storage-zfs:%{_libdir}/libvirt/storage-backend/libvirt_storage_backend_zfs.so"
  "opt:daemon-driver-qemu:%{_sysconfdir}/libvirt/virtqemud.conf"
  "opt:daemon-driver-qemu:%{_datadir}/augeas/lenses/virtqemud.aug"
  "opt:daemon-driver-qemu:%{_datadir}/augeas/lenses/tests/test_virtqemud.aug"
  "opt:daemon-driver-qemu:%{_unitdir}/virtqemud.service"
  "opt:daemon-driver-qemu:%{_unitdir}/virtqemud.socket"
  "opt:daemon-driver-qemu:%{_unitdir}/virtqemud-ro.socket"
  "opt:daemon-driver-qemu:%{_unitdir}/virtqemud-admin.socket"
  "opt:daemon-driver-qemu:%{_sbindir}/virtqemud"
  "opt:daemon-driver-qemu:%{_sysconfdir}/logrotate.d/virtqemud"
  "opt:daemon-driver-qemu:%{_sysconfdir}/libvirt/qemu.conf"
  "opt:daemon-driver-qemu:%{_sysconfdir}/libvirt/qemu-lockd.conf"
  "opt:daemon-driver-qemu:%{_sysconfdir}/logrotate.d/libvirtd.qemu"
  "opt:daemon-driver-qemu:%{_datadir}/augeas/lenses/libvirtd_qemu.aug"
  "opt:daemon-driver-qemu:%{_datadir}/augeas/lenses/tests/test_libvirtd_qemu.aug"
  "opt:daemon-driver-qemu:%{_libdir}/libvirt/connection-driver/libvirt_driver_qemu.so"
  "opt:daemon-driver-qemu:%{_bindir}/virt-qemu-run"
  "opt:daemon-driver-qemu:%{_mandir}/man1/virt-qemu-run.1*"
  "opt:daemon-driver-qemu:%{_mandir}/man8/virtqemud.8*"
  "opt:daemon-driver-qemu:%{_sysusersdir}/libvirt-qemu.conf"
  "opt:daemon-driver-lxc:%{_sysconfdir}/libvirt/virtlxcd.conf"
  "opt:daemon-driver-lxc:%{_datadir}/augeas/lenses/virtlxcd.aug"
  "opt:daemon-driver-lxc:%{_datadir}/augeas/lenses/tests/test_virtlxcd.aug"
  "opt:daemon-driver-lxc:%{_unitdir}/virtlxcd.service"
  "opt:daemon-driver-lxc:%{_unitdir}/virtlxcd.socket"
  "opt:daemon-driver-lxc:%{_unitdir}/virtlxcd-ro.socket"
  "opt:daemon-driver-lxc:%{_unitdir}/virtlxcd-admin.socket"
  "opt:daemon-driver-lxc:%{_sbindir}/virtlxcd"
  "opt:daemon-driver-lxc:%{_sysconfdir}/logrotate.d/virtlxcd"
  "opt:daemon-driver-lxc:%{_sysconfdir}/libvirt/lxc.conf"
  "opt:daemon-driver-lxc:%{_sysconfdir}/logrotate.d/libvirtd.lxc"
  "opt:daemon-driver-lxc:%{_datadir}/augeas/lenses/libvirtd_lxc.aug"
  "opt:daemon-driver-lxc:%{_datadir}/augeas/lenses/tests/test_libvirtd_lxc.aug"
  "opt:daemon-driver-lxc:%{_libexecdir}/libvirt_lxc"
  "opt:daemon-driver-lxc:%{_libdir}/libvirt/connection-driver/libvirt_driver_lxc.so"
  "opt:daemon-driver-lxc:%{_mandir}/man8/virtlxcd.8*"
  "opt:daemon-driver-libxl:%{_sysconfdir}/libvirt/virtxend.conf"
  "opt:daemon-driver-libxl:%{_datadir}/augeas/lenses/virtxend.aug"
  "opt:daemon-driver-libxl:%{_datadir}/augeas/lenses/tests/test_virtxend.aug"
  "opt:daemon-driver-libxl:%{_unitdir}/virtxend.service"
  "opt:daemon-driver-libxl:%{_unitdir}/virtxend.socket"
  "opt:daemon-driver-libxl:%{_unitdir}/virtxend-ro.socket"
  "opt:daemon-driver-libxl:%{_unitdir}/virtxend-admin.socket"
  "opt:daemon-driver-libxl:%{_sbindir}/virtxend"
  "opt:daemon-driver-libxl:%{_sysconfdir}/logrotate.d/virtxend"
  "opt:daemon-driver-libxl:%{_sysconfdir}/libvirt/libxl.conf"
  "opt:daemon-driver-libxl:%{_sysconfdir}/logrotate.d/libvirtd.libxl"
  "opt:daemon-driver-libxl:%{_sysconfdir}/libvirt/libxl-lockd.conf"
  "opt:daemon-driver-libxl:%{_datadir}/augeas/lenses/libvirtd_libxl.aug"
  "opt:daemon-driver-libxl:%{_datadir}/augeas/lenses/tests/test_libvirtd_libxl.aug"
  "opt:daemon-driver-libxl:%{_libdir}/libvirt/connection-driver/libvirt_driver_libxl.so"
  "opt:daemon-driver-libxl:%{_mandir}/man8/virtxend.8*"
  "opt:daemon-driver-vbox:%{_sysconfdir}/libvirt/virtvboxd.conf"
  "opt:daemon-driver-vbox:%{_datadir}/augeas/lenses/virtvboxd.aug"
  "opt:daemon-driver-vbox:%{_datadir}/augeas/lenses/tests/test_virtvboxd.aug"
  "opt:daemon-driver-vbox:%{_unitdir}/virtvboxd.service"
  "opt:daemon-driver-vbox:%{_unitdir}/virtvboxd.socket"
  "opt:daemon-driver-vbox:%{_unitdir}/virtvboxd-ro.socket"
  "opt:daemon-driver-vbox:%{_unitdir}/virtvboxd-admin.socket"
  "opt:daemon-driver-vbox:%{_sbindir}/virtvboxd"
  "opt:daemon-driver-vbox:%{_sysconfdir}/logrotate.d/virtvboxd"
  "opt:daemon-driver-vbox:%{_libdir}/libvirt/connection-driver/libvirt_driver_vbox.so"
  "opt:daemon-driver-vbox:%{_mandir}/man8/virtvboxd.8*"
  "opt:daemon-plugin-sanlock:%{_sysconfdir}/libvirt/qemu-sanlock.conf"
  "opt:daemon-plugin-sanlock:%{_sysconfdir}/libvirt/libxl-sanlock.conf"
  "opt:daemon-plugin-sanlock:%{_libdir}/libvirt/lock-driver/sanlock.so"
  "opt:daemon-plugin-sanlock:%{_datadir}/augeas/lenses/libvirt_sanlock.aug"
  "opt:daemon-plugin-sanlock:%{_datadir}/augeas/lenses/tests/test_libvirt_sanlock.aug"
  "opt:daemon-plugin-sanlock:%{_sbindir}/virt-sanlock-cleanup"
  "opt:daemon-plugin-sanlock:%{_mandir}/man8/virt-sanlock-cleanup.8*"
  "opt:daemon-plugin-sanlock:%{_libexecdir}/libvirt_sanlock_helper"
  "opt:daemon-driver-ch:%{_sbindir}/virtchd"
  "opt:daemon-driver-ch:%{_sysconfdir}/logrotate.d/virtchd"
  "opt:daemon-driver-ch:%{_sysconfdir}/libvirt/virtchd.conf"
  "opt:daemon-driver-ch:%{_datadir}/augeas/lenses/virtchd.aug"
  "opt:daemon-driver-ch:%{_datadir}/augeas/lenses/tests/test_virtchd.aug"
  "opt:daemon-driver-ch:%{_unitdir}/virtchd-admin.socket"
  "opt:daemon-driver-ch:%{_unitdir}/virtchd-ro.socket"
  "opt:daemon-driver-ch:%{_unitdir}/virtchd.service"
  "opt:daemon-driver-ch:%{_unitdir}/virtchd.socket"
  "opt:daemon-driver-ch:%{_libdir}/libvirt/connection-driver/libvirt_driver_ch.so"
  "opt:daemon-driver-ch:%{_sysconfdir}/libvirt/ch.conf"
  "opt:daemon-driver-ch:%{_datadir}/augeas/lenses/libvirtd_ch.aug"
  "opt:daemon-driver-ch:%{_datadir}/augeas/lenses/tests/test_libvirtd_ch.aug"
  "opt:client:%{_mandir}/man1/virsh.1*"
  "opt:client:%{_mandir}/man1/virt-xml-validate.1*"
  "opt:client:%{_mandir}/man1/virt-pki-query-dn.1*"
  "opt:client:%{_mandir}/man1/virt-pki-validate.1*"
  "opt:client:%{_mandir}/man7/virkey*.7*"
  "opt:client:%{_bindir}/virsh"
  "opt:client:%{_bindir}/virt-xml-validate"
  "opt:client:%{_bindir}/virt-pki-query-dn"
  "opt:client:%{_bindir}/virt-pki-validate"
  "opt:client:%{_datadir}/bash-completion/completions/virsh"
  "opt:client-qemu:%{_mandir}/man1/virt-qemu-qmp-proxy.1*"
  "opt:client-qemu:%{_mandir}/man1/virt-qemu-sev-validate.1*"
  "opt:client-qemu:%{_bindir}/virt-qemu-qmp-proxy"
  "opt:client-qemu:%{_bindir}/virt-qemu-sev-validate"
  "opt:libs:%{_datadir}/locale"
  "opt:libs:%{_sysconfdir}/libvirt/libvirt.conf"
  "opt:libs:%{_sysconfdir}/libvirt/libvirt-admin.conf"
  "opt:libs:%{_libdir}/libvirt.so.*"
  "opt:libs:%{_libdir}/libvirt-qemu.so.*"
  "opt:libs:%{_libdir}/libvirt-lxc.so.*"
  "opt:libs:%{_libdir}/libvirt-admin.so.*"
  "opt:libs:%{_datadir}/libvirt/test-screenshot.png"
  "opt:libs:%{_datadir}/libvirt/schemas/*.rng"
  "opt:libs:%{_datadir}/systemtap/tapset/libvirt_probes*.stp"
  "opt:libs:%{_datadir}/systemtap/tapset/libvirt_functions.stp"
  "opt:libs:%{_datadir}/systemtap/tapset/libvirt_qemu_probes*.stp"
  "opt:libs:%{_datadir}/libvirt/cpu_map/*.xml"
  "opt:wireshark:%{wireshark_plugindir}/libvirt.so"
  "opt:nss:%{_libdir}/libnss_libvirt.so.2"
  "opt:nss:%{_libdir}/libnss_libvirt_guest.so.2"
  "opt:ssh-proxy:%{_sysconfdir}/ssh/ssh_config.d/30-libvirt-ssh-proxy.conf"
  "opt:ssh-proxy:%{_libexecdir}/libvirt-ssh-proxy"
  "opt:login-shell:%{_bindir}/virt-login-shell"
  "opt:login-shell:%{_libexecdir}/virt-login-shell-helper"
  "opt:login-shell:%{_sysconfdir}/libvirt/virt-login-shell.conf"
  "opt:login-shell:%{_sysusersdir}/libvirt-login-shell.conf"
  "opt:login-shell:%{_mandir}/man1/virt-login-shell.1*"
  "opt:devel:%{_libdir}/libvirt.so"
  "opt:devel:%{_libdir}/libvirt-admin.so"
  "opt:devel:%{_libdir}/libvirt-qemu.so"
  "opt:devel:%{_libdir}/libvirt-lxc.so"
  "opt:devel:%{_includedir}/libvirt/virterror.h"
  "opt:devel:%{_includedir}/libvirt/libvirt.h"
  "opt:devel:%{_includedir}/libvirt/libvirt-admin.h"
  "opt:devel:%{_includedir}/libvirt/libvirt-common.h"
  "opt:devel:%{_includedir}/libvirt/libvirt-domain.h"
  "opt:devel:%{_includedir}/libvirt/libvirt-domain-checkpoint.h"
  "opt:devel:%{_includedir}/libvirt/libvirt-domain-snapshot.h"
  "opt:devel:%{_includedir}/libvirt/libvirt-event.h"
  "opt:devel:%{_includedir}/libvirt/libvirt-host.h"
  "opt:devel:%{_includedir}/libvirt/libvirt-interface.h"
  "opt:devel:%{_includedir}/libvirt/libvirt-network.h"
  "opt:devel:%{_includedir}/libvirt/libvirt-nodedev.h"
  "opt:devel:%{_includedir}/libvirt/libvirt-nwfilter.h"
  "opt:devel:%{_includedir}/libvirt/libvirt-secret.h"
  "opt:devel:%{_includedir}/libvirt/libvirt-storage.h"
  "opt:devel:%{_includedir}/libvirt/libvirt-stream.h"
  "opt:devel:%{_includedir}/libvirt/libvirt-qemu.h"
  "opt:devel:%{_includedir}/libvirt/libvirt-lxc.h"
  "opt:devel:%{_libdir}/pkgconfig/libvirt.pc"
  "opt:devel:%{_libdir}/pkgconfig/libvirt-admin.pc"
  "opt:devel:%{_libdir}/pkgconfig/libvirt-qemu.pc"
  "opt:devel:%{_libdir}/pkgconfig/libvirt-lxc.pc"
  "opt:devel:%{_datadir}/libvirt/api/libvirt-api.xml"
  "opt:devel:%{_datadir}/libvirt/api/libvirt-admin-api.xml"
  "opt:devel:%{_datadir}/libvirt/api/libvirt-qemu-api.xml"
  "opt:devel:%{_datadir}/libvirt/api/libvirt-lxc-api.xml"
  "opt:mingw32-libvirt:%{mingw32_datadir}/locale"
  "opt:mingw32-libvirt:%{mingw32_sysconfdir}/libvirt/libvirt.conf"
  "opt:mingw32-libvirt:%{mingw32_sysconfdir}/libvirt/libvirt-admin.conf"
  "opt:mingw32-libvirt:%{mingw32_bindir}/libvirt-0.dll"
  "opt:mingw32-libvirt:%{mingw32_bindir}/virsh.exe"
  "opt:mingw32-libvirt:%{mingw32_bindir}/virt-admin.exe"
  "opt:mingw32-libvirt:%{mingw32_bindir}/virt-xml-validate"
  "opt:mingw32-libvirt:%{mingw32_bindir}/virt-pki-query-dn.exe"
  "opt:mingw32-libvirt:%{mingw32_bindir}/virt-pki-validate.exe"
  "opt:mingw32-libvirt:%{mingw32_bindir}/libvirt-lxc-0.dll"
  "opt:mingw32-libvirt:%{mingw32_bindir}/libvirt-qemu-0.dll"
  "opt:mingw32-libvirt:%{mingw32_bindir}/libvirt-admin-0.dll"
  "opt:mingw32-libvirt:%{mingw32_libdir}/libvirt.dll.a"
  "opt:mingw32-libvirt:%{mingw32_libdir}/pkgconfig/libvirt.pc"
  "opt:mingw32-libvirt:%{mingw32_libdir}/pkgconfig/libvirt-qemu.pc"
  "opt:mingw32-libvirt:%{mingw32_libdir}/pkgconfig/libvirt-lxc.pc"
  "opt:mingw32-libvirt:%{mingw32_libdir}/pkgconfig/libvirt-admin.pc"
  "opt:mingw32-libvirt:%{mingw32_libdir}/libvirt-lxc.dll.a"
  "opt:mingw32-libvirt:%{mingw32_libdir}/libvirt-qemu.dll.a"
  "opt:mingw32-libvirt:%{mingw32_libdir}/libvirt-admin.dll.a"
  "opt:mingw32-libvirt:%{mingw32_datadir}/libvirt/schemas/*.rng"
  "opt:mingw32-libvirt:%{mingw32_datadir}/libvirt/api/libvirt-api.xml"
  "opt:mingw32-libvirt:%{mingw32_datadir}/libvirt/api/libvirt-lxc-api.xml"
  "opt:mingw32-libvirt:%{mingw32_datadir}/libvirt/api/libvirt-qemu-api.xml"
  "opt:mingw32-libvirt:%{mingw32_datadir}/libvirt/api/libvirt-admin-api.xml"
  "opt:mingw32-libvirt:%{mingw32_datadir}/libvirt/cpu_map/*.xml"
  "opt:mingw32-libvirt:%{mingw32_datadir}/libvirt/test-screenshot.png"
  "opt:mingw32-libvirt:%{mingw32_includedir}/libvirt/libvirt.h"
  "opt:mingw32-libvirt:%{mingw32_includedir}/libvirt/libvirt-common.h"
  "opt:mingw32-libvirt:%{mingw32_includedir}/libvirt/libvirt-domain.h"
  "opt:mingw32-libvirt:%{mingw32_includedir}/libvirt/libvirt-domain-checkpoint.h"
  "opt:mingw32-libvirt:%{mingw32_includedir}/libvirt/libvirt-domain-snapshot.h"
  "opt:mingw32-libvirt:%{mingw32_includedir}/libvirt/libvirt-event.h"
  "opt:mingw32-libvirt:%{mingw32_includedir}/libvirt/libvirt-host.h"
  "opt:mingw32-libvirt:%{mingw32_includedir}/libvirt/libvirt-interface.h"
  "opt:mingw32-libvirt:%{mingw32_includedir}/libvirt/libvirt-network.h"
  "opt:mingw32-libvirt:%{mingw32_includedir}/libvirt/libvirt-nodedev.h"
  "opt:mingw32-libvirt:%{mingw32_includedir}/libvirt/libvirt-nwfilter.h"
  "opt:mingw32-libvirt:%{mingw32_includedir}/libvirt/libvirt-secret.h"
  "opt:mingw32-libvirt:%{mingw32_includedir}/libvirt/libvirt-storage.h"
  "opt:mingw32-libvirt:%{mingw32_includedir}/libvirt/libvirt-stream.h"
  "opt:mingw32-libvirt:%{mingw32_includedir}/libvirt/virterror.h"
  "opt:mingw32-libvirt:%{mingw32_includedir}/libvirt/libvirt-lxc.h"
  "opt:mingw32-libvirt:%{mingw32_includedir}/libvirt/libvirt-qemu.h"
  "opt:mingw32-libvirt:%{mingw32_includedir}/libvirt/libvirt-admin.h"
  "opt:mingw32-libvirt:%{mingw32_mandir}/man1/virsh.1*"
  "opt:mingw32-libvirt:%{mingw32_mandir}/man1/virt-admin.1*"
  "opt:mingw32-libvirt:%{mingw32_mandir}/man1/virt-xml-validate.1*"
  "opt:mingw32-libvirt:%{mingw32_mandir}/man1/virt-pki-query-dn.1*"
  "opt:mingw32-libvirt:%{mingw32_mandir}/man1/virt-pki-validate.1*"
  "opt:mingw32-libvirt:%{mingw32_mandir}/man7/virkey*.7*"
  "opt:mingw64-libvirt:%{mingw64_datadir}/locale"
  "opt:mingw64-libvirt:%{mingw64_sysconfdir}/libvirt/libvirt.conf"
  "opt:mingw64-libvirt:%{mingw64_sysconfdir}/libvirt/libvirt-admin.conf"
  "opt:mingw64-libvirt:%{mingw64_bindir}/libvirt-0.dll"
  "opt:mingw64-libvirt:%{mingw64_bindir}/virsh.exe"
  "opt:mingw64-libvirt:%{mingw64_bindir}/virt-admin.exe"
  "opt:mingw64-libvirt:%{mingw64_bindir}/virt-xml-validate"
  "opt:mingw64-libvirt:%{mingw64_bindir}/virt-pki-query-dn.exe"
  "opt:mingw64-libvirt:%{mingw64_bindir}/virt-pki-validate.exe"
  "opt:mingw64-libvirt:%{mingw64_bindir}/libvirt-lxc-0.dll"
  "opt:mingw64-libvirt:%{mingw64_bindir}/libvirt-qemu-0.dll"
  "opt:mingw64-libvirt:%{mingw64_bindir}/libvirt-admin-0.dll"
  "opt:mingw64-libvirt:%{mingw64_libdir}/libvirt.dll.a"
  "opt:mingw64-libvirt:%{mingw64_libdir}/pkgconfig/libvirt.pc"
  "opt:mingw64-libvirt:%{mingw64_libdir}/pkgconfig/libvirt-qemu.pc"
  "opt:mingw64-libvirt:%{mingw64_libdir}/pkgconfig/libvirt-lxc.pc"
  "opt:mingw64-libvirt:%{mingw64_libdir}/pkgconfig/libvirt-admin.pc"
  "opt:mingw64-libvirt:%{mingw64_libdir}/libvirt-lxc.dll.a"
  "opt:mingw64-libvirt:%{mingw64_libdir}/libvirt-qemu.dll.a"
  "opt:mingw64-libvirt:%{mingw64_libdir}/libvirt-admin.dll.a"
  "opt:mingw64-libvirt:%{mingw64_datadir}/libvirt/schemas/*.rng"
  "opt:mingw64-libvirt:%{mingw64_datadir}/libvirt/api/libvirt-api.xml"
  "opt:mingw64-libvirt:%{mingw64_datadir}/libvirt/api/libvirt-lxc-api.xml"
  "opt:mingw64-libvirt:%{mingw64_datadir}/libvirt/api/libvirt-qemu-api.xml"
  "opt:mingw64-libvirt:%{mingw64_datadir}/libvirt/api/libvirt-admin-api.xml"
  "opt:mingw64-libvirt:%{mingw64_datadir}/libvirt/cpu_map/*.xml"
  "opt:mingw64-libvirt:%{mingw64_datadir}/libvirt/test-screenshot.png"
  "opt:mingw64-libvirt:%{mingw64_includedir}/libvirt/libvirt.h"
  "opt:mingw64-libvirt:%{mingw64_includedir}/libvirt/libvirt-common.h"
  "opt:mingw64-libvirt:%{mingw64_includedir}/libvirt/libvirt-domain.h"
  "opt:mingw64-libvirt:%{mingw64_includedir}/libvirt/libvirt-domain-checkpoint.h"
  "opt:mingw64-libvirt:%{mingw64_includedir}/libvirt/libvirt-domain-snapshot.h"
  "opt:mingw64-libvirt:%{mingw64_includedir}/libvirt/libvirt-event.h"
  "opt:mingw64-libvirt:%{mingw64_includedir}/libvirt/libvirt-host.h"
  "opt:mingw64-libvirt:%{mingw64_includedir}/libvirt/libvirt-interface.h"
  "opt:mingw64-libvirt:%{mingw64_includedir}/libvirt/libvirt-network.h"
  "opt:mingw64-libvirt:%{mingw64_includedir}/libvirt/libvirt-nodedev.h"
  "opt:mingw64-libvirt:%{mingw64_includedir}/libvirt/libvirt-nwfilter.h"
  "opt:mingw64-libvirt:%{mingw64_includedir}/libvirt/libvirt-secret.h"
  "opt:mingw64-libvirt:%{mingw64_includedir}/libvirt/libvirt-storage.h"
  "opt:mingw64-libvirt:%{mingw64_includedir}/libvirt/libvirt-stream.h"
  "opt:mingw64-libvirt:%{mingw64_includedir}/libvirt/virterror.h"
  "opt:mingw64-libvirt:%{mingw64_includedir}/libvirt/libvirt-lxc.h"
  "opt:mingw64-libvirt:%{mingw64_includedir}/libvirt/libvirt-qemu.h"
  "opt:mingw64-libvirt:%{mingw64_includedir}/libvirt/libvirt-admin.h"
  "opt:mingw64-libvirt:%{mingw64_mandir}/man1/virsh.1*"
  "opt:mingw64-libvirt:%{mingw64_mandir}/man1/virt-admin.1*"
  "opt:mingw64-libvirt:%{mingw64_mandir}/man1/virt-xml-validate.1*"
  "opt:mingw64-libvirt:%{mingw64_mandir}/man1/virt-pki-query-dn.1*"
  "opt:mingw64-libvirt:%{mingw64_mandir}/man1/virt-pki-validate.1*"
  "opt:mingw64-libvirt:%{mingw64_mandir}/man7/virkey*.7*"
)
%oreon_autosplit "${oreon_split_args[@]}"

%check

%if %{with_native}
export VIR_TEST_DEBUG=1
%meson_test --no-suite syntax-check --timeout-multiplier 10
%endif

%define libvirt_rpmstatedir %{_localstatedir}/lib/rpm-state/libvirt

%define libvirt_systemd_schedule_preset() \
    mkdir -p %{libvirt_rpmstatedir} || : \
    for unit in %{?*}; do \
        if ! test -e %{_unitdir}/$unit; then \
            touch %{libvirt_rpmstatedir}/preset-$unit || : \
        fi \
    done \
    %{nil}

%define libvirt_systemd_perform_preset() \
    %{?7:%{error:Too many arguments}} \
    for unit in %{?2} %{?3} %{?4} %{?5} %{?6} %1; do \
        if test -e %{libvirt_rpmstatedir}/preset-$unit; then \
            /usr/bin/systemctl --no-reload preset $unit || : \
        fi \
        rm -f %{libvirt_rpmstatedir}/preset-$unit \
    done \
    rmdir %{libvirt_rpmstatedir} 2>/dev/null || : \
    %{nil}

%define libvirt_systemd_schedule_restart() \
    mkdir -p %{libvirt_rpmstatedir} || : \
    touch %{libvirt_rpmstatedir}/restart-%1 || : \
    %{nil}

%define libvirt_systemd_perform_restart() \
    if test -d /run/systemd/system && \
       test -e %{libvirt_rpmstatedir}/restart-%1; then \
        /usr/bin/systemctl try-restart %1 >/dev/null 2>&1 || : \
    fi \
    rm -f %{libvirt_rpmstatedir}/restart-%1 \
    rmdir %{libvirt_rpmstatedir} 2>/dev/null || : \
    %{nil}

%define libvirt_systemd_schedule_reload() \
    mkdir -p %{libvirt_rpmstatedir} || : \
    touch %{libvirt_rpmstatedir}/reload-%1 || : \
    %{nil}

%define libvirt_systemd_perform_reload() \
    if test -d /run/systemd/system && \
       test -e %{libvirt_rpmstatedir}/reload-%1; then \
        /usr/bin/systemctl try-reload-or-restart %1 >/dev/null 2>&1 || : \
    fi \
    rm -f %{libvirt_rpmstatedir}/reload-%1 \
    rmdir %{libvirt_rpmstatedir} 2>/dev/null || : \
    %{nil}

%define libvirt_systemd_disable() \
    if test -d /run/systemd/system; then \
        /usr/bin/systemctl --no-reload disable --now %{?*} || : \
    else \
        /usr/bin/systemctl --no-reload disable %{?*} || : \
    fi \
    %{nil}

%define libvirt_systemd_restart_pre() \
    %libvirt_systemd_schedule_preset %{?*} \
    %libvirt_systemd_schedule_restart %1 \
    %{nil}

%define libvirt_systemd_reload_pre() \
    %libvirt_systemd_schedule_preset %{?*} \
    %libvirt_systemd_schedule_reload %1 \
    %{nil}

%define libvirt_systemd_noaction_pre() \
    %libvirt_systemd_schedule_preset %{?*} \
    %{nil}

%define libvirt_systemd_posttrans() \
    %libvirt_systemd_perform_preset %{?*} \
    %libvirt_systemd_perform_reload %1 \
    %libvirt_systemd_perform_restart %1 \
    %{nil}

%define libvirt_systemd_preun() \
    if [ $1 -lt 1 ]; then \
        %libvirt_systemd_disable %{?*} \
    fi \
    %{nil}

%define libvirt_systemd_unix_pre() %libvirt_systemd_restart_pre %1.service %1.socket %1-ro.socket %1-admin.socket
%define libvirt_systemd_unix_posttrans() %libvirt_systemd_posttrans %1.service %1.socket %1-ro.socket %1-admin.socket
%define libvirt_systemd_unix_preun() %libvirt_systemd_preun %1.service %1.socket %1-ro.socket %1-admin.socket

%define libvirt_systemd_inet_pre() %libvirt_systemd_restart_pre %1.service %1.socket %1-ro.socket %1-admin.socket %1-tls.socket %1-tcp.socket
%define libvirt_systemd_inet_posttrans() %libvirt_systemd_posttrans %1.service %1.socket %1-ro.socket %1-admin.socket %1-tls.socket %1-tcp.socket
%define libvirt_systemd_inet_preun() %libvirt_systemd_preun %1.service %1.socket %1-ro.socket %1-admin.socket %1-tls.socket %1-tcp.socket

%define libvirt_systemd_privileged_pre() %libvirt_systemd_reload_pre %1.service %1.socket %1-admin.socket
%define libvirt_systemd_privileged_posttrans() %libvirt_systemd_posttrans %1.service %1.socket %1-admin.socket
%define libvirt_systemd_privileged_preun() %libvirt_systemd_preun %1.service %1.socket %1-admin.socket

%define libvirt_systemd_oneshot_pre() %libvirt_systemd_noaction_pre %1.service
%define libvirt_systemd_oneshot_posttrans() %libvirt_systemd_posttrans %1.service
%define libvirt_systemd_oneshot_preun() %libvirt_systemd_preun %1.service

%define libvirt_systemd_config_pre() %libvirt_systemd_schedule_restart %1.service
%define libvirt_systemd_config_posttrans() %libvirt_systemd_perform_restart %1.service

%if %{with_native}
%pre daemon
%libvirt_sysconfig_pre libvirtd
%libvirt_systemd_inet_pre libvirtd

%posttrans daemon
%libvirt_sysconfig_posttrans libvirtd
%libvirt_systemd_inet_posttrans libvirtd

%preun daemon
%libvirt_systemd_inet_preun libvirtd

%pre daemon-common
%libvirt_sysconfig_pre libvirt-guests
%libvirt_systemd_oneshot_pre libvirt-guests
    %if %{with_account_add}
getent group libvirt >/dev/null || groupadd -r libvirt
exit 0
    %endif

%posttrans daemon-common
%libvirt_sysconfig_posttrans libvirt-guests
%libvirt_systemd_oneshot_posttrans libvirt-guests

%preun daemon-common
%libvirt_systemd_oneshot_preun libvirt-guests

%pre daemon-lock
%libvirt_sysconfig_pre virtlockd
%libvirt_systemd_privileged_pre virtlockd

%posttrans daemon-lock
%libvirt_sysconfig_posttrans virtlockd
%libvirt_systemd_privileged_posttrans virtlockd

%preun daemon-lock
%libvirt_systemd_privileged_preun virtlockd

%pre daemon-log
%libvirt_sysconfig_pre virtlogd
%libvirt_systemd_privileged_pre virtlogd

%posttrans daemon-log
%libvirt_sysconfig_posttrans virtlogd
%libvirt_systemd_privileged_posttrans virtlogd

%preun daemon-log
%libvirt_systemd_privileged_preun virtlogd

%pre daemon-proxy
%libvirt_sysconfig_pre virtproxyd
%libvirt_systemd_inet_pre virtproxyd

%posttrans daemon-proxy
%libvirt_sysconfig_posttrans virtproxyd
%libvirt_systemd_inet_posttrans virtproxyd

%preun daemon-proxy
%libvirt_systemd_inet_preun virtproxyd

%pre daemon-driver-network
%libvirt_sysconfig_pre virtnetworkd
%libvirt_systemd_unix_pre virtnetworkd

%post daemon-driver-network
    %if %{with_firewalld_zone}
    %firewalld_reload
    %endif

%posttrans daemon-driver-network
%libvirt_sysconfig_posttrans virtnetworkd
%libvirt_systemd_unix_posttrans virtnetworkd

%preun daemon-driver-network
%libvirt_systemd_unix_preun virtnetworkd

%postun daemon-driver-network
    %if %{with_firewalld_zone}
    %firewalld_reload
    %endif

%pre daemon-driver-nwfilter
%libvirt_sysconfig_pre virtnwfilterd
%libvirt_systemd_unix_pre virtnwfilterd

%posttrans daemon-driver-nwfilter
%libvirt_sysconfig_posttrans virtnwfilterd
%libvirt_systemd_unix_posttrans virtnwfilterd

%preun daemon-driver-nwfilter
%libvirt_systemd_unix_preun virtnwfilterd

%pre daemon-driver-nodedev
%libvirt_sysconfig_pre virtnodedevd
%libvirt_systemd_unix_pre virtnodedevd

%posttrans daemon-driver-nodedev
%libvirt_sysconfig_posttrans virtnodedevd
%libvirt_systemd_unix_posttrans virtnodedevd

%preun daemon-driver-nodedev
%libvirt_systemd_unix_preun virtnodedevd

%pre daemon-driver-interface
%libvirt_sysconfig_pre virtinterfaced
%libvirt_systemd_unix_pre virtinterfaced

%posttrans daemon-driver-interface
%libvirt_sysconfig_posttrans virtinterfaced
%libvirt_systemd_unix_posttrans virtinterfaced

%preun daemon-driver-interface
%libvirt_systemd_unix_preun virtinterfaced

%pre daemon-driver-secret
%libvirt_sysconfig_pre virtsecretd
%libvirt_systemd_unix_pre virtsecretd
%libvirt_systemd_oneshot_pre virt-secret-init-encryption

%posttrans daemon-driver-secret
%libvirt_sysconfig_posttrans virtsecretd
%libvirt_systemd_unix_posttrans virtsecretd
%libvirt_systemd_unix_posttrans virt-secret-init-encryption

%preun daemon-driver-secret
%libvirt_systemd_unix_preun virtsecretd
%libvirt_systemd_unix_preun virt-secret-init-encryption

%pre daemon-driver-storage-core
%libvirt_sysconfig_pre virtstoraged
%libvirt_systemd_unix_pre virtstoraged

%posttrans daemon-driver-storage-core
%libvirt_sysconfig_posttrans virtstoraged
%libvirt_systemd_unix_posttrans virtstoraged

%preun daemon-driver-storage-core
%libvirt_systemd_unix_preun virtstoraged

    %if %{with_qemu}
%pre daemon-driver-qemu
%libvirt_sysconfig_pre virtqemud
%libvirt_systemd_unix_pre virtqemud

        %if %{with_account_add}
getent group 'kvm' >/dev/null || groupadd -f -g '36' -r 'kvm' || :
getent group 'qemu' >/dev/null || groupadd -f -g '107' -r 'qemu' || :
if ! getent passwd 'qemu' >/dev/null; then
  if ! getent passwd '107' >/dev/null; then
    useradd -r -u '107' -g 'qemu' -G 'kvm' -d '/' -s '/sbin/nologin' -c 'qemu user' 'qemu' || :
  else
    useradd -r -g 'qemu' -G 'kvm' -d '/' -s '/sbin/nologin' -c 'qemu user' 'qemu' || :
  fi
fi
exit 0
        %endif

%posttrans daemon-driver-qemu
%libvirt_sysconfig_posttrans virtqemud
%libvirt_systemd_unix_posttrans virtqemud

%preun daemon-driver-qemu
%libvirt_systemd_unix_preun virtqemud
    %endif

    %if %{with_lxc}
%pre daemon-driver-lxc
%libvirt_sysconfig_pre virtlxcd
%libvirt_systemd_unix_pre virtlxcd

%posttrans daemon-driver-lxc
%libvirt_sysconfig_posttrans virtlxcd
%libvirt_systemd_unix_posttrans virtlxcd

%preun daemon-driver-lxc
%libvirt_systemd_unix_preun virtlxcd
    %endif

    %if %{with_vbox}
%pre daemon-driver-vbox
%libvirt_sysconfig_pre virtvboxd
%libvirt_systemd_unix_pre virtvboxd

%posttrans daemon-driver-vbox
%libvirt_sysconfig_posttrans virtvboxd
%libvirt_systemd_unix_posttrans virtvboxd

%preun daemon-driver-vbox
%libvirt_systemd_unix_preun virtvboxd
    %endif

    %if %{with_libxl}
%pre daemon-driver-libxl
%libvirt_sysconfig_pre virtxend
%libvirt_systemd_unix_pre virtxend

%posttrans daemon-driver-libxl
%libvirt_sysconfig_posttrans virtxend
%libvirt_systemd_unix_posttrans virtxend

%preun daemon-driver-libxl
%libvirt_systemd_unix_preun virtxend
    %endif

    %if %{with_ch}
%pre daemon-driver-ch
%libvirt_sysconfig_pre virtchd
%libvirt_systemd_unix_pre virtchd

%posttrans daemon-driver-ch
%libvirt_sysconfig_posttrans virtchd
%libvirt_systemd_unix_posttrans virtchd

%preun daemon-driver-ch
%libvirt_systemd_unix_preun virtchd
    %endif

%pre daemon-config-network
%libvirt_systemd_config_pre libvirtd
%libvirt_systemd_config_pre virtnetworkd

%post daemon-config-network
if test $1 -eq 1 && test ! -f %{_sysconfdir}/libvirt/qemu/networks/default.xml ; then
    orig_sub=122
    sub=${orig_sub}
    nl='
'
    routes="${nl}$(ip route show | cut -d' ' -f1)${nl}"
    case ${routes} in
      *"${nl}192.168.${orig_sub}.0/24${nl}"*)
        for new_sub in $(seq 124 254); do
          case ${routes} in
          *"${nl}192.168.${new_sub}.0/24${nl}"*)
            ;;
          *)
            sub=$new_sub
            break;
            ;;
          esac
        done
        ;;
      *)
        ;;
    esac

    sed -e "s/${orig_sub}/${sub}/g" \
         < %{_datadir}/libvirt/networks/default.xml \
         > %{_sysconfdir}/libvirt/qemu/networks/default.xml
    ln -s ../default.xml %{_sysconfdir}/libvirt/qemu/networks/autostart/default.xml
    chmod 0600 %{_sysconfdir}/libvirt/qemu/networks/default.xml
fi

%posttrans daemon-config-network
%libvirt_systemd_config_posttrans libvirtd
%libvirt_systemd_config_posttrans virtnetworkd

%pre daemon-config-nwfilter
%libvirt_systemd_config_pre libvirtd
%libvirt_systemd_config_pre virtnwfilterd

%post daemon-config-nwfilter
for datadir_file in %{_datadir}/libvirt/nwfilter/*.xml; do
  sysconfdir_file=%{_sysconfdir}/libvirt/nwfilter/$(basename "$datadir_file")
  if [ ! -f "$sysconfdir_file" ]; then
    install -m 0600 "$datadir_file" "$sysconfdir_file"
  fi
done

%posttrans daemon-config-nwfilter
%libvirt_systemd_config_posttrans libvirtd
%libvirt_systemd_config_posttrans virtnwfilterd

    %if %{with_lxc}
%pre login-shell
        %if %{with_account_add}
getent group virtlogin >/dev/null || groupadd -r virtlogin
exit 0
        %endif
    %endif
%endif

%if %{with_native}
%files

%files docs
%doc AUTHORS.rst NEWS.rst README.rst
%doc libvirt-docs/*
    %if %{with_libvirtd}

%oreon_files daemon
%dir %{_datadir}/augeas/lenses
%dir %{_datadir}/augeas/lenses/tests
    %endif

%oreon_files daemon-common
%dir %{_datadir}/libvirt/
%ghost %dir %{_rundir}/libvirt/
%ghost %dir %attr(0700, root, root) %{_rundir}/libvirt/common/
%dir %attr(0755, root, root) %{_localstatedir}/lib/libvirt/
%dir %attr(0711, root, root) %{_localstatedir}/lib/libvirt/images/
%dir %attr(0711, root, root) %{_localstatedir}/lib/libvirt/filesystems/
%dir %attr(0711, root, root) %{_localstatedir}/lib/libvirt/boot/
%dir %attr(0711, root, root) %{_localstatedir}/cache/libvirt/
%dir %attr(0755, root, root) %{_libdir}/libvirt/
%dir %attr(0755, root, root) %{_libdir}/libvirt/connection-driver/
%dir %attr(0755, root, root) %{_libdir}/libvirt/storage-backend/
%dir %attr(0755, root, root) %{_libdir}/libvirt/storage-file/
%dir %attr(0755, root, root) %{_libdir}/libvirt/lock-driver/
%dir %attr(0700, root, root) %{_localstatedir}/log/libvirt/

%oreon_files daemon-lock
    %if %{with_qemu}
    %endif

%oreon_files daemon-plugin-lockd

%oreon_files daemon-log

%oreon_files daemon-proxy

%oreon_files daemon-config-network
%dir %{_datadir}/libvirt/networks/
%ghost %{_sysconfdir}/libvirt/qemu/networks/default.xml
%ghost %{_sysconfdir}/libvirt/qemu/networks/autostart/default.xml

%oreon_files daemon-config-nwfilter
%dir %{_datadir}/libvirt/nwfilter/
%ghost %{_sysconfdir}/libvirt/nwfilter/*.xml

%oreon_files daemon-driver-interface
%ghost %dir %attr(0700, root, root) %{_rundir}/libvirt/interface/

%oreon_files daemon-driver-network
%dir %attr(0700, root, root) %{_sysconfdir}/libvirt/qemu/
%dir %attr(0700, root, root) %{_sysconfdir}/libvirt/qemu/networks/
%dir %attr(0700, root, root) %{_sysconfdir}/libvirt/qemu/networks/autostart
%ghost %dir %{_rundir}/libvirt/network/
%dir %attr(0700, root, root) %{_localstatedir}/lib/libvirt/network/
%dir %attr(0755, root, root) %{_localstatedir}/lib/libvirt/dnsmasq/
    %if %{with_firewalld_zone}
    %endif

%oreon_files daemon-driver-nodedev
%ghost %dir %attr(0700, root, root) %{_rundir}/libvirt/nodedev/

%oreon_files daemon-driver-nwfilter
%dir %attr(0700, root, root) %{_sysconfdir}/libvirt/nwfilter/
%ghost %dir %{_rundir}/libvirt/network/
%ghost %dir %attr(0700, root, root) %{_rundir}/libvirt/nwfilter-binding/
%ghost %dir %attr(0700, root, root) %{_rundir}/libvirt/nwfilter/

%oreon_files daemon-driver-secret
%dir %attr(0755, root, root) %{_unitdir}/libvirtd.service.d/
%dir %attr(0700, root, root) %{_sysconfdir}/libvirt/secrets/
%dir %attr(0700, root, root) %{_localstatedir}/lib/libvirt/secrets/
%ghost %dir %attr(0700, root, root) %{_rundir}/libvirt/secrets/

%files daemon-driver-storage

%oreon_files daemon-driver-storage-core
%dir %attr(0700, root, root) %{_sysconfdir}/libvirt/storage/
%dir %attr(0700, root, root) %{_sysconfdir}/libvirt/storage/autostart/
%ghost %dir %{_rundir}/libvirt/storage/

%oreon_files daemon-driver-storage-disk

%oreon_files daemon-driver-storage-logical

%oreon_files daemon-driver-storage-scsi

%oreon_files daemon-driver-storage-iscsi
    %if %{with_storage_iscsi_direct}

%oreon_files daemon-driver-storage-iscsi-direct
    %endif

%oreon_files daemon-driver-storage-mpath
    %if %{with_storage_gluster}

%oreon_files daemon-driver-storage-gluster
    %endif
    %if %{with_storage_zfs}

%oreon_files daemon-driver-storage-zfs
    %endif
    %if %{with_qemu}

%oreon_files daemon-driver-qemu
%dir %attr(0700, root, root) %{_sysconfdir}/libvirt/qemu/
%dir %attr(0700, root, root) %{_sysconfdir}/libvirt/qemu/autostart/
%dir %attr(0700, root, root) %{_localstatedir}/log/libvirt/qemu/
%ghost %dir %attr(0755, %{qemu_user}, %{qemu_group}) %{_rundir}/libvirt/qemu/
%ghost %dir %attr(0770, %{qemu_user}, %{qemu_group}) %{_rundir}/libvirt/qemu/dbus/
%ghost %dir %attr(0755, %{qemu_user}, %{qemu_group}) %{_rundir}/libvirt/qemu/passt/
%ghost %dir %attr(0755, %{qemu_user}, %{qemu_group}) %{_rundir}/libvirt/qemu/slirp/
%ghost %dir %attr(0770, %{qemu_user}, %{qemu_group}) %{_rundir}/libvirt/qemu/swtpm/
%dir %attr(0751, %{qemu_user}, %{qemu_group}) %{_localstatedir}/lib/libvirt/qemu/
%dir %attr(0751, %{qemu_user}, %{qemu_group}) %{_localstatedir}/lib/libvirt/qemu/checkpoint/
%dir %attr(0751, %{qemu_user}, %{qemu_group}) %{_localstatedir}/lib/libvirt/qemu/dump/
%dir %attr(0751, %{qemu_user}, %{qemu_group}) %{_localstatedir}/lib/libvirt/qemu/nvram/
%dir %attr(0751, %{qemu_user}, %{qemu_group}) %{_localstatedir}/lib/libvirt/qemu/ram/
%dir %attr(0751, %{qemu_user}, %{qemu_group}) %{_localstatedir}/lib/libvirt/qemu/save/
%dir %attr(0751, %{qemu_user}, %{qemu_group}) %{_localstatedir}/lib/libvirt/qemu/snapshot/
%dir %attr(0751, %{qemu_user}, %{qemu_group}) %{_localstatedir}/lib/libvirt/qemu/varstore/
%dir %attr(0750, root, root) %{_localstatedir}/cache/libvirt/qemu/
%dir %attr(0711, root, root) %{_localstatedir}/lib/libvirt/swtpm/
%dir %attr(0730, tss, tss) %{_localstatedir}/log/swtpm/libvirt/qemu/
    %endif
    %if %{with_lxc}

%oreon_files daemon-driver-lxc
%dir %attr(0700, root, root) %{_localstatedir}/log/libvirt/lxc/
%dir %attr(0700, root, root) %{_sysconfdir}/libvirt/lxc/
%dir %attr(0700, root, root) %{_sysconfdir}/libvirt/lxc/autostart/
%ghost %dir %{_rundir}/libvirt/lxc/
%dir %attr(0700, root, root) %{_localstatedir}/lib/libvirt/lxc/
    %endif
    %if %{with_libxl}

%oreon_files daemon-driver-libxl
%dir %attr(0700, root, root) %{_sysconfdir}/libvirt/libxl/
%dir %attr(0700, root, root) %{_sysconfdir}/libvirt/libxl/autostart/
%dir %attr(0700, root, root) %{_localstatedir}/log/libvirt/libxl/
%ghost %dir %{_rundir}/libvirt/libxl/
%dir %attr(0700, root, root) %{_localstatedir}/lib/libvirt/libxl/
%dir %attr(0700, root, root) %{_localstatedir}/lib/libvirt/libxl/channel/
%dir %attr(0700, root, root) %{_localstatedir}/lib/libvirt/libxl/channel/target/
%dir %attr(0700, root, root) %{_localstatedir}/lib/libvirt/libxl/dump/
%dir %attr(0700, root, root) %{_localstatedir}/lib/libvirt/libxl/save/
    %endif
    %if %{with_vbox}

%oreon_files daemon-driver-vbox
    %endif
    %if %{with_qemu_tcg}

%files daemon-qemu
    %endif
    %if %{with_qemu_kvm}

%files daemon-kvm
    %endif
    %if %{with_lxc}

%files daemon-lxc
    %endif
    %if %{with_libxl}

%files daemon-xen
    %endif
    %if %{with_vbox}

%files daemon-vbox
    %endif
    %if %{with_sanlock}

%oreon_files daemon-plugin-sanlock
        %if %{with_qemu}
        %endif
        %if %{with_libxl}
        %endif
%dir %attr(0770, root, sanlock) %{_localstatedir}/lib/libvirt/sanlock
    %endif
    %if %{with_ch}

%oreon_files daemon-driver-ch
    %endif

%oreon_files client
    %if %{with_qemu}

%oreon_files client-qemu
    %endif

%oreon_files libs
%license COPYING COPYING.LESSER
%dir %attr(0700, root, root) %{_sysconfdir}/libvirt/
%dir %{_datadir}/libvirt/
%dir %{_datadir}/libvirt/schemas/
%dir %{_datadir}/systemtap/tapset/
    %if %{with_qemu}
    %endif
%dir %{_datadir}/libvirt/cpu_map
    %if %{with_wireshark}

%oreon_files wireshark
    %endif

%oreon_files nss

%oreon_files ssh-proxy
    %if %{with_lxc}

%oreon_files login-shell
    %endif

%oreon_files devel
%dir %{_includedir}/libvirt
%dir %{_datadir}/libvirt/api/
%endif
%if %{with_mingw32}

%oreon_files -n mingw32-libvirt
%dir %{mingw32_sysconfdir}/libvirt/
%dir %{mingw32_datadir}/libvirt/
%dir %{mingw32_datadir}/libvirt/schemas/
%dir %{mingw32_datadir}/libvirt/api/
%dir %{mingw32_includedir}/libvirt
%endif
%if %{with_mingw64}

%oreon_files -n mingw64-libvirt
%dir %{mingw64_sysconfdir}/libvirt/
%dir %{mingw64_datadir}/libvirt/
%dir %{mingw64_datadir}/libvirt/schemas/
%dir %{mingw64_datadir}/libvirt/api/
%dir %{mingw64_includedir}/libvirt
%endif


%changelog
%autochangelog
