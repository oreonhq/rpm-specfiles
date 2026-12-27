# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 1a9e4545100e412e5404879689e07be8d9ded2b9675745984dbe115ec3e61355
%global source1_hash 418eae53b6eb16852fe14799e4044a27f1c696ac79a6c3bf5bc123c1e7ef9324
%global source2_key_fpr 81F5E2832BD2545A1897B713AA99442FB680B620
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

%bcond testsuite 0
%if %{with testsuite}
%global debug_package %{nil}
%endif

%bcond includelibs 0

%bcond ccache 0

%bcond clustering 1

%{!?_make_verbose:%define _make_verbose V=1 VERBOSE=1}

%bcond dc 1

%bcond libsmbclient 1

%bcond libwbclient 1

%bcond winexe 1

%ifarch aarch64 ppc64le s390x x86_64 riscv64 loongarch64
%bcond vfs_glusterfs %{?with_bootstrap:0}%{!?with_bootstrap:1}
%else
%bcond vfs_glusterfs 0
%endif

%ifarch aarch64 ppc64le s390x x86_64 riscv64 loongarch64
%bcond vfs_io_uring 1
%else
%bcond vfs_io_uring 0
%endif

%ifnarch i686
%bcond pcp_pmda %{?with_bootstrap:0}%{!?with_bootstrap:1}
%endif

%bcond etcd_mutex 0

%bcond prometheus 1

%ifarch aarch64 ppc64le s390x x86_64 riscv64 loongarch64
%bcond lmdb 1
%else
%bcond lmdb 0
%endif

%bcond varlink %{?with_bootstrap:0}%{!?with_bootstrap:1}

%global samba_version 4.25.4

%global samba_release %autorelease

%global pre_release %nil
%if "x%{?pre_release}" != "x"
%global samba_release %autorelease -p -e %pre_release
%endif

%global libdcerpc_binding_so_version 0
%global libdcerpc_server_core_so_version 0
%global libdcerpc_so_version 0
%global libndr_krb5pac_so_version 0
%global libndr_nbt_so_version 0
%global libndr_so_version 6
%global libndr_standard_so_version 0
%global libnetapi_so_version 1
%global libsamba_credentials_so_version 1
%global libsamba_errors_so_version 1
%global libsamba_hostconfig_so_version 0
%global libsamba_passdb_so_version 0
%global libsamba_policy_so_version 0
%global libsamba_util_so_version 0
%global libsamdb_so_version 0
%global libsmbconf_so_version 0
%global libsmbldap_so_version 2
%global libtevent_util_so_version 0

%global libsmbclient_so_version 0
%global libwbclient_so_version 0

%global talloc_version 2.5.0
%global tdb_version 1.4.15
%global tevent_version 0.17.2

%global required_mit_krb5 1.20.1

%global _hardened_build 1
%undefine _strict_symbol_defs_build

%global _systemd_extra "Environment=KRB5CCNAME=FILE:/run/samba/krb5cc_samba"

%{?python3_sitearch: %global python3_sitearch %{python3_sitearch}}

Name:           samba
Version:        %{samba_version}
Release:        %{samba_release}

Epoch:          2

%global samba_depver %{epoch}:%{version}-%{release}

Summary:        Server and Client software to interoperate with Windows machines
License:        GPL-3.0-or-later AND LGPL-3.0-or-later
URL:            https://www.samba.org

Source0:        https://download.samba.org/pub/samba/stable/samba-%{version}%{pre_release}.tar.gz
Source1:        https://download.samba.org/pub/samba/stable/samba-%{version}%{pre_release}.tar.asc
Source2:        samba-pubkey_AA99442FB680B620.gpg

Source10:       samba.logrotate
Source11:       smb.conf.vendor
Source12:       smb.conf.example
Source13:       pam_winbind.conf
Source14:       samba.pamd
Source15:       usershares.conf.vendor
Source16:       samba-systemd-sysusers.conf
Source17:       samba-usershares-systemd-sysusers.conf
Source18:       samba-winbind-systemd-sysusers.conf

Source201:      README.downgrade
Source202:      samba.abignore

Requires(pre): %{name}-common = %{samba_depver}
Requires: %{name}-common = %{samba_depver}
Requires: %{name}-ndr-libs = %{samba_depver}
Requires: %{name}-common-tools = %{samba_depver}
Requires: %{name}-client-libs = %{samba_depver}
Requires: %{name}-libs = %{samba_depver}
Requires: %{name}-dcerpc = %{samba_depver}
Requires: libldb = %{samba_depver}
Requires: libnetapi = %{samba_depver}
%if %{with libwbclient}
Requires(post): libwbclient = %{samba_depver}
Requires: libwbclient = %{samba_depver}
%endif

Requires: pam

Provides: samba4 = %{samba_depver}
Obsoletes: samba4 < %{samba_depver}

Provides: samba-doc = %{samba_depver}
Obsoletes: samba-doc < %{samba_depver}

Provides: samba-domainjoin-gui = %{samba_depver}
Obsoletes: samba-domainjoin-gui < %{samba_depver}

Provides: samba-swat = %{samba_depver}
Obsoletes: samba-swat < %{samba_depver}

Provides: samba4-swat = %{samba_depver}
Obsoletes: samba4-swat < %{samba_depver}

Provides: bundled(libreplace) = %{samba_depver}

BuildRequires: oreon-rpm-macros
BuildRequires: make
BuildRequires: clang
BuildRequires: gcc
BuildRequires: glibc-gconv-extra
BuildRequires: avahi-devel
BuildRequires: bison
BuildRequires: cups-devel
BuildRequires: dbus-devel
BuildRequires: docbook-style-xsl
BuildRequires: doxygen
BuildRequires: e2fsprogs-devel
BuildRequires: flex
BuildRequires: gawk
BuildRequires: gnupg2
BuildRequires: gnutls-devel >= 3.4.7
BuildRequires: gpgme-devel
BuildRequires: jansson-devel
BuildRequires: krb5-devel >= %{required_mit_krb5}
BuildRequires: libacl-devel
BuildRequires: libaio-devel
BuildRequires: libarchive-devel
BuildRequires: libattr-devel
BuildRequires: libcap-devel
BuildRequires: libicu-devel
BuildRequires: cmocka-devel
BuildRequires: libtirpc-devel
BuildRequires: libuuid-devel
BuildRequires: libxcrypt-devel
BuildRequires: libxslt
%if %{with lmdb}
BuildRequires: lmdb
BuildRequires: lmdb-devel >= 0.9.16
%endif
%if %{with winexe}
BuildRequires: mingw32-gcc
BuildRequires: mingw64-gcc
%endif
BuildRequires: ncurses-devel
BuildRequires: openldap-devel
BuildRequires: pam-devel
BuildRequires: perl-interpreter
BuildRequires: perl-generators
BuildRequires: perl(Archive::Tar)
BuildRequires: perl(Test::More)
BuildRequires: popt-devel
BuildRequires: python3-cryptography
BuildRequires: python3-devel
BuildRequires: python3-dns
BuildRequires: python3-requests
BuildRequires: python3-setuptools
BuildRequires: quota-devel
BuildRequires: readline-devel
BuildRequires: rpcgen
BuildRequires: rpcsvc-proto-devel
BuildRequires: sed
BuildRequires: systemd-rpm-macros
BuildRequires: libtasn1-devel
BuildRequires: libtasn1-tools
BuildRequires: xfsprogs-devel
BuildRequires: xz
BuildRequires: zlib-devel >= 1.2.3

BuildRequires: pkgconfig(libsystemd)
BuildRequires: pkgconfig(libngtcp2)
BuildRequires: pkgconfig(libngtcp2_crypto_gnutls)

%if %{with varlink}
BuildRequires: pkgconfig(libvarlink) >= 24
%endif

%ifnarch i686
BuildRequires: mold
%endif

%if %{with vfs_glusterfs}
BuildRequires: glusterfs-api-devel >= 3.4.0.16
BuildRequires: glusterfs-devel >= 3.4.0.16
%endif

%if %{with vfs_io_uring}
BuildRequires: liburing-devel >= 0.4
%endif

%if %{with pcp_pmda}
BuildRequires: pcp-libs-devel
%endif
%if %{with etcd_mutex}
BuildRequires: python3-etcd
%endif
%if %{with prometheus}
BuildRequires: libevent-devel
%endif

BuildRequires: cepces-certmonger >= 0.3.8

BuildRequires: perl(ExtUtils::MakeMaker)
BuildRequires: perl(FindBin)
BuildRequires: perl(Parse::Yapp)

%if %{without includelibs}
BuildRequires: libtalloc-devel >= %{talloc_version}
BuildRequires: python3-talloc-devel >= %{talloc_version}

BuildRequires: libtevent-devel >= %{tevent_version}
BuildRequires: python3-tevent >= %{tevent_version}

BuildRequires: libtdb-devel >= %{tdb_version}
BuildRequires: python3-tdb >= %{tdb_version}
%endif

%if %{with dc}
BuildRequires: bind
BuildRequires: krb5-server >= %{required_mit_krb5}
BuildRequires: python3-dateutil
BuildRequires: python3-gpg
BuildRequires: python3-markdown
BuildRequires: python3-pyasn1 >= 0.4.8
BuildRequires: python3-setproctitle

%if %{without includelibs}
BuildRequires: tdb-tools
%endif

%endif

%if %{with testsuite}
BuildRequires: bind
BuildRequires: glibc-langpack-en
BuildRequires: git
BuildRequires: gnutls-utils
BuildRequires: jq
BuildRequires: krb5-pkinit
BuildRequires: krb5-workstation
BuildRequires: nss_wrapper
BuildRequires: pam_wrapper
BuildRequires: perl-Archive-Tar
BuildRequires: perl-Digest-MD5
BuildRequires: perl-ExtUtils-MakeMaker
BuildRequires: perl-JSON
BuildRequires: perl-JSON-Parse
BuildRequires: perl-Parse-Yapp
BuildRequires: perl-Test-Base
BuildRequires: psmisc
BuildRequires: python3-libpamtest
BuildRequires: python3-varlink
BuildRequires: resolv_wrapper
BuildRequires: rsync
BuildRequires: socket_wrapper
BuildRequires: sudo
BuildRequires: uid_wrapper
%endif

%global __requires_exclude_from ^%{_docdir}/.*$
%global __provides_exclude_from ^%{_docdir}/.*$

%description
Samba is the standard Windows interoperability suite of programs for Linux and
Unix.

%package client
Summary: Samba client programs
Requires(pre): %{name}-common = %{samba_depver}
Requires: %{name}-common = %{samba_depver}
Requires: %{name}-ndr-libs = %{samba_depver}
Requires: %{name}-client-libs = %{samba_depver}
Requires: libldb = %{samba_depver}
%if %{with libsmbclient}
Requires: libsmbclient = %{samba_depver}
%endif
%if %{with libwbclient}
Requires: libwbclient = %{samba_depver}
%endif

Provides: samba4-client = %{samba_depver}
Obsoletes: samba4-client < %{samba_depver}

Requires(post): %{_sbindir}/update-alternatives
Requires(postun): %{_sbindir}/update-alternatives

Provides: bundled(libreplace) = %{samba_depver}

%description client
The %{name}-client package provides some SMB/CIFS clients to complement
the built-in SMB/CIFS filesystem in Linux. These clients allow access
of SMB/CIFS shares and printing to SMB/CIFS printers.

%package core-libs
Summary: Samba core libraries
Requires(pre): %{name}-common = %{samba_depver}
Requires: %{name}-common = %{samba_depver}

Provides: bundled(libreplace) = %{samba_depver}

%description core-libs
The samba-core-libs package contains foundational libraries needed by
both Samba servers and clients. This includes error handling, utilities,
and basic support libraries.

%package ndr-libs
Summary: Samba NDR libraries
Requires(pre): %{name}-common = %{samba_depver}
Requires: %{name}-common = %{samba_depver}
Requires: %{name}-core-libs = %{samba_depver}

Provides: %{name}-common-libs = %{samba_depver}
Obsoletes: %{name}-common-libs < %{samba_depver}

%if %{without dc} && %{without testsuite}
Obsoletes: samba-dc < %{samba_depver}
Obsoletes: samba-dc-libs < %{samba_depver}
Obsoletes: samba-dc-bind-dlz < %{samba_depver}
%endif

%if %{with clustering}
%if %{without testsuite}
Obsoletes: ctdb-tests < %{samba_depver}
Obsoletes: ctdb-tests-debuginfo < %{samba_depver}
%endif
%endif

%if %{without vfs_glusterfs}
Obsoletes: samba-vfs-glusterfs < %{samba_depver}
%endif

%description ndr-libs
The samba-ndr-libs package contains NDR (Network Data Representation)
encoding libraries used by both Samba servers and clients.

%package client-libs
Summary: Samba client libraries
Requires(pre): %{name}-common = %{samba_depver}
Requires: %{name}-common = %{samba_depver}
Requires: %{name}-ndr-libs = %{samba_depver}
Requires: libldb = %{samba_depver}
%if %{with libwbclient}
Requires: libwbclient = %{samba_depver}
%endif
Requires: krb5-libs >= %{required_mit_krb5}
Requires: glibc-gconv-extra

%description client-libs
The samba-client-libs package contains internal libraries needed by the
SMB/CIFS clients.

%package common
Summary: Files used by both Samba servers and clients
BuildArch: noarch

Requires(post): (systemd-standalone-tmpfiles or systemd)
Recommends:     logrotate

Provides: samba4-common = %{samba_depver}
Obsoletes: samba4-common < %{samba_depver}

%description common
samba-common provides files necessary for both the server and client
packages of Samba.

%package common-tools
Summary: Tools for Samba clients
Requires: samba-ndr-libs = %{samba_depver}
Requires: samba-client-libs = %{samba_depver}
Requires: samba-libs = %{samba_depver}
Requires: samba-ldb-ldap-modules = %{samba_depver}
Requires: libldb = %{samba_depver}
Requires: libnetapi = %{samba_depver}
%if %{with libwbclient}
Requires: libwbclient = %{samba_depver}
%endif

Provides: bundled(libreplace) = %{samba_depver}

%description common-tools
The samba-common-tools package contains tools for SMB/CIFS clients.

%package tools
Summary: Tools for Samba servers
Requires: python3-%{name} = %{samba_depver}
Requires: python3-%{name}-dc = %{samba_depver}
%if %{with dc}
%if %{with lmdb}
Requires: lmdb
%endif
Requires: tdb-tools
Requires: python3-gpg
%endif

%description tools
The samba-tools package contains tools for Samba servers
and for GPO management on domain members.

%package dcerpc
Summary: DCE RPC binaries
Requires: samba-ndr-libs = %{samba_depver}
Requires: samba-client-libs = %{samba_depver}
Requires: samba-libs = %{samba_depver}
Requires: libldb = %{samba_depver}
Requires: libnetapi = %{samba_depver}
%if %{with libwbclient}
Requires: libwbclient = %{samba_depver}
%endif

%description dcerpc
The samba-dcerpc package contains binaries that serve DCERPC over named pipes.

%if %{with dc} || %{with testsuite}
%package dc
Summary: Samba AD Domain Controller
Requires: %{name} = %{samba_depver}
Requires: %{name}-client-libs = %{samba_depver}
Requires: %{name}-ndr-libs = %{samba_depver}
Requires: %{name}-common-tools = %{samba_depver}
Requires: %{name}-tools = %{samba_depver}
Requires: %{name}-libs = %{samba_depver}
Requires: %{name}-dc-provision = %{samba_depver}
Requires: %{name}-dc-libs = %{samba_depver}
Requires: %{name}-winbind = %{samba_depver}

%if %{with libwbclient}
Requires(post): libwbclient = %{samba_depver}
Requires: libwbclient = %{samba_depver}
%endif

Requires: ldb-tools
Requires: python3-setproctitle
Requires: libldb = %{samba_depver}
Requires: python3-%{name} = %{samba_depver}
Requires: python3-%{name}-dc = %{samba_depver}
Requires: krb5-server >= %{required_mit_krb5}
Requires: bind

Provides: samba4-dc = %{samba_depver}
Obsoletes: samba4-dc < %{samba_depver}

Provides: bundled(libreplace) = %{samba_depver}

%description dc
The samba-dc package provides AD Domain Controller functionality

%package dc-provision
Summary: Samba AD files to provision a DC
BuildArch: noarch

%description dc-provision
The samba-dc-provision package provides files to setup a domain controller

%endif

%package dc-libs
Summary: Samba AD Domain Controller Libraries
Requires: %{name}-client-libs = %{samba_depver}
Requires: %{name}-ndr-libs = %{samba_depver}
Requires: %{name}-libs = %{samba_depver}
Requires: libldb = %{samba_depver}
Requires: libwbclient = %{samba_depver}

Provides: samba4-dc-libs = %{samba_depver}
Obsoletes: samba4-dc-libs < %{samba_depver}

Provides: bundled(libreplace) = %{samba_depver}

%description dc-libs
The %{name}-dc-libs package contains the libraries needed by the DC to
link against the SMB, RPC and other protocols.

%if %{with dc} || %{with testsuite}
%package dc-bind-dlz
Summary: Bind DLZ module for Samba AD
Requires: %{name}-client-libs = %{samba_depver}
Requires: %{name}-common = %{samba_depver}
Requires: %{name}-dc-libs = %{samba_depver}
Requires: %{name}-dc = %{samba_depver}
Requires: %{name}-libs = %{samba_depver}
Requires: bind
Requires: libldb = %{samba_depver}
Requires: libwbclient = %{samba_depver}

Provides: bundled(libreplace) = %{samba_depver}

%description dc-bind-dlz
The %{name}-dc-bind-dlz package contains the libraries for bind to manage all
name server related details of Samba AD.
%endif

%package devel
Summary: Developer tools for Samba libraries
Requires: %{name}-core-libs = %{samba_depver}
Requires: %{name}-client-libs = %{samba_depver}
Requires: %{name}-ndr-libs = %{samba_depver}
Requires: %{name}-libs = %{samba_depver}
Requires: %{name}-dc-libs = %{samba_depver}
Requires: libnetapi = %{samba_depver}

Provides: samba4-devel = %{samba_depver}
Obsoletes: samba4-devel < %{samba_depver}
Provides: python3-samba-devel = %{samba_depver}
Obsoletes: python3-samba-devel < %{samba_depver}

%description devel
The %{name}-devel package contains the header files for the libraries
needed to develop programs that link against the SMB, RPC and other
libraries in the Samba suite.

%if %{with vfs_io_uring}
%package vfs-iouring
Summary: Samba VFS module for io_uring
Requires: %{name} = %{samba_depver}
Requires: %{name}-libs = %{samba_depver}
Requires: %{name}-client-libs = %{samba_depver}
Requires: libldb = %{samba_depver}
Requires: libwbclient = %{samba_depver}

Provides: bundled(libreplace) = %{samba_depver}

%description vfs-iouring
Samba VFS module for io_uring instance integration.
%endif

%if %{with vfs_glusterfs}
%package vfs-glusterfs
Summary: Samba VFS module for GlusterFS
Requires: glusterfs-api >= 3.4.0.16
Requires: glusterfs >= 3.4.0.16
Requires: %{name} = %{samba_depver}
Requires: %{name}-ndr-libs = %{samba_depver}
Requires: %{name}-client-libs = %{samba_depver}
Requires: %{name}-libs = %{samba_depver}
Requires: libldb = %{samba_depver}
%if %{with libwbclient}
Requires: libwbclient = %{samba_depver}
%endif

Obsoletes: samba-glusterfs < %{samba_depver}
Provides: samba-glusterfs = %{samba_depver}

Provides: bundled(libreplace) = %{samba_depver}

%description vfs-glusterfs
Samba VFS module for GlusterFS integration.
%endif

%package gpupdate
Summary: Samba GPO support for clients
Requires: cepces-certmonger
Requires: certmonger
Requires: %{name}-ldb-ldap-modules = %{samba_depver}
Requires: python3-%{name} = %{samba_depver}
Requires: python3-%{name}-dc = %{samba_depver}
BuildArch: noarch

%description gpupdate
This package provides the samba-gpupdate tool to apply Group Policy Objects
(GPO) on Samba clients.

%package krb5-printing
Summary: Samba CUPS backend for printing with Kerberos
Requires(pre): %{name}-client
Requires: %{name}-client = %{samba_depver}
Requires: %{name}-client-libs = %{samba_depver}

Requires(post): %{_sbindir}/update-alternatives
Requires(postun): %{_sbindir}/update-alternatives

%description krb5-printing
If you need Kerberos for print jobs to a printer connection to cups via the SMB
backend, then you need to install that package. It will allow cups to access
the Kerberos credentials cache of the user issuing the print job.

%package ldb-ldap-modules
Summary: Samba ldap modules for ldb
Requires: %{name}-client-libs = %{samba_depver}
Requires: %{name}-ndr-libs = %{samba_depver}
Requires: libldb = %{samba_depver}
Requires: libwbclient = %{samba_depver}

%description ldb-ldap-modules
This package contains the ldb ldap modules required by samba-tool and
samba-gpupdate.

%package libs
Summary: Samba libraries
Requires: %{name}-ndr-libs = %{samba_depver}
Requires: %{name}-client-libs = %{samba_depver}
Requires: libldb = %{samba_depver}
%if %{with libwbclient}
Requires: libwbclient = %{samba_depver}
%endif

Provides: samba4-libs = %{samba_depver}
Obsoletes: samba4-libs < %{samba_depver}

Provides: bundled(libreplace) = %{samba_depver}

%description libs
The %{name}-libs package contains the libraries needed by programs that link
against the SMB, RPC and other protocols provided by the Samba suite.

%package -n libnetapi
Summary: The NETAPI library
Requires(pre): %{name}-common = %{samba_depver}
Requires: %{name}-common = %{samba_depver}
Requires: %{name}-ndr-libs = %{samba_depver}
Requires: %{name}-client-libs = %{samba_depver}
Requires: libldb = %{samba_depver}
Requires: libwbclient = %{samba_depver}

%description -n libnetapi
This contains the NETAPI library from the Samba suite.

%package -n libnetapi-devel
Summary: Developer tools for the NETAPI library
Requires: libnetapi = %{samba_depver}

%description -n libnetapi-devel
The libnetapi-devel package contains the header files and libraries needed to
develop programs that link against the NETAPI library in the Samba suite.

%if %{with libsmbclient}
%package -n libsmbclient
Summary: The SMB client library
Requires(pre): %{name}-common = %{samba_depver}
Requires: %{name}-common = %{samba_depver}
Requires: %{name}-ndr-libs = %{samba_depver}
Requires: %{name}-client-libs = %{samba_depver}
Requires: libldb = %{samba_depver}
%if %{with libwbclient}
Requires: libwbclient = %{samba_depver}
%endif

%description -n libsmbclient
The libsmbclient contains the SMB client library from the Samba suite.

%package -n libsmbclient-devel
Summary: Developer tools for the SMB client library
Requires: libsmbclient = %{samba_depver}

%description -n libsmbclient-devel
The libsmbclient-devel package contains the header files and libraries needed
to develop programs that link against the SMB client library in the Samba
suite.
%endif

%if %{with libwbclient}
%package -n libwbclient
Summary: The winbind client library
Conflicts: sssd-libwbclient

%description -n libwbclient
The libwbclient package contains the winbind client library from the Samba
suite.

%package -n libwbclient-devel
Summary: Developer tools for the winbind library
Requires: libwbclient = %{samba_depver}
Conflicts: sssd-libwbclient-devel

Provides: samba-winbind-devel = %{samba_depver}
Obsoletes: samba-winbind-devel < %{samba_depver}

%description -n libwbclient-devel
The libwbclient-devel package provides developer tools for the wbclient
library.
%endif

%package -n python3-%{name}
Summary: Samba Python3 libraries
Requires: %{name}-client-libs = %{samba_depver}
Requires: %{name}-ndr-libs = %{samba_depver}
Requires: %{name}-libs = %{samba_depver}
Requires: %{name}-dc-libs = %{samba_depver}
Requires: python3-cryptography
Requires: python3-dns
Requires: python3-ldb
Requires: python3-requests
Requires: python3-talloc
Requires: python3-tdb
Requires: python3-tevent
Requires: libldb = %{samba_depver}
%if %{with libsmbclient}
Requires: libsmbclient = %{samba_depver}
%endif
%if %{with libwbclient}
Requires: libwbclient = %{samba_depver}
%endif

Provides: bundled(libreplace) = %{samba_depver}

%description -n python3-%{name}
The python3-%{name} package contains the Python 3 libraries needed by programs
that use SMB, RPC and other Samba provided protocols in Python 3 programs.

%package -n python3-samba-test
Summary: Samba Python libraries
Requires: python3-%{name} = %{samba_depver}
Requires: %{name}-client-libs = %{samba_depver}
Requires: %{name}-libs = %{samba_depver}

%description -n python3-samba-test
The python3-%{name}-test package contains the Python libraries used by the test suite of Samba.
If you want to run full set of Samba tests, you need to install this package.

%package -n python3-samba-dc
Summary: Samba Python libraries for Samba AD
Requires: %{name}-client-libs = %{samba_depver}
Requires: %{name}-dc-libs = %{samba_depver}
Requires: python3-%{name} = %{samba_depver}
Requires: python3-markdown
Requires: libldb = %{samba_depver}
Requires: libwbclient = %{samba_depver}

%description -n python3-samba-dc
The python3-%{name}-dc package contains the Python libraries needed by programs
to manage Samba AD.

%package pidl
Summary: Perl IDL compiler
Requires: perl-interpreter
Requires: perl(FindBin)
Requires: perl(Parse::Yapp)
BuildArch: noarch

Provides: samba4-pidl = %{samba_depver}
Obsoletes: samba4-pidl < %{samba_depver}

%description pidl
The %{name}-pidl package contains the Perl IDL compiler used by Samba
and Wireshark to parse IDL and similar protocols

%package test
Summary: Testing tools for Samba servers and clients
Requires: %{name} = %{samba_depver}
Requires: %{name}-common = %{samba_depver}
Requires: %{name}-winbind = %{samba_depver}

Requires: %{name}-ndr-libs = %{samba_depver}
Requires: %{name}-client-libs = %{samba_depver}
Requires: %{name}-libs = %{samba_depver}
Requires: %{name}-test-libs = %{samba_depver}
%if %{with dc} || %{with testsuite}
Requires: %{name}-dc-libs = %{samba_depver}
%endif
Requires: %{name}-libs = %{samba_depver}
Requires: libldb = %{samba_depver}
Requires: libnetapi = %{samba_depver}
%if %{with libsmbclient}
Requires: libsmbclient = %{samba_depver}
%endif
%if %{with libwbclient}
Requires: libwbclient = %{samba_depver}
%endif
Requires: python3-%{name} = %{samba_depver}
Requires: perl(Archive::Tar)

Provides: samba4-test = %{samba_depver}
Obsoletes: samba4-test < %{samba_depver}

Provides: bundled(libreplace) = %{samba_depver}

%description test
%{name}-test provides testing tools for both the server and client
packages of Samba.

%package test-libs
Summary: Libraries need by the testing tools for Samba servers and clients
Requires: %{name}-ndr-libs = %{samba_depver}
Requires: %{name}-client-libs = %{samba_depver}
Requires: %{name}-libs = %{samba_depver}
Requires: libldb = %{samba_depver}
%if %{with libwbclient}
Requires: libwbclient = %{samba_depver}
%endif

Provides: %{name}-test-devel = %{samba_depver}
Obsoletes: %{name}-test-devel < %{samba_depver}

Provides: bundled(libreplace) = %{samba_depver}

%description test-libs
%{name}-test-libs provides libraries required by the testing tools.

%package usershares
Summary: Provides support for non-root user shares
Requires: %{name} = %{samba_depver}
Requires: %{name}-common-tools = %{samba_depver}
BuildArch: noarch

%description usershares
Installing this package will provide a configuration file, group and
directories to support non-root user shares. You can configure them
as a user using the `net usershare` command.

%package winbind
Summary: Samba winbind
Requires(pre): %{name}-common = %{samba_depver}
Requires: %{name}-common = %{samba_depver}
Requires: %{name}-ndr-libs = %{samba_depver}
Requires(post): %{name}-ndr-libs = %{samba_depver}
Requires: %{name}-common-tools = %{samba_depver}
Requires: %{name}-client-libs = %{samba_depver}
Requires(post): %{name}-client-libs = %{samba_depver}
Requires: %{name}-libs = %{samba_depver}
Requires(post): %{name}-libs = %{samba_depver}
Requires: %{name}-winbind-modules = %{samba_depver}
Suggests: %{name}-tools = %{samba_depver}
Requires: libldb = %{samba_depver}

%if %{with libwbclient}
Requires(post): libwbclient = %{samba_depver}
Requires: libwbclient = %{samba_depver}
%endif
Requires: %{name}-dcerpc = %{samba_depver}

Provides: samba4-winbind = %{samba_depver}
Obsoletes: samba4-winbind < %{samba_depver}

Provides: bundled(libreplace) = %{samba_depver}

%description winbind
The samba-winbind package provides the winbind NSS library, and some client
tools.  Winbind enables Linux to be a full member in Windows domains and to use
Windows user and group accounts on Linux.

%package winbind-clients
Summary: Samba winbind clients
Requires: %{name}-common = %{samba_depver}
Requires: %{name}-ndr-libs = %{samba_depver}
Requires: %{name}-client-libs = %{samba_depver}
Requires: %{name}-libs = %{samba_depver}
Requires: %{name}-winbind = %{samba_depver}
Requires: libldb = %{samba_depver}
%if %{with libwbclient}
Requires: libwbclient = %{samba_depver}
%endif

Provides: samba4-winbind-clients = %{samba_depver}
Obsoletes: samba4-winbind-clients < %{samba_depver}

Provides: bundled(libreplace) = %{samba_depver}

%description winbind-clients
The samba-winbind-clients package provides the wbinfo and ntlm_auth
tool.

%package winbind-krb5-locator
Summary: Samba winbind krb5 locator
%if %{with libwbclient}
Requires: libwbclient = %{samba_depver}
Requires: %{name}-winbind = %{samba_depver}
%else
Requires: %{name}-libs = %{samba_depver}
%endif
Requires: samba-client-libs = %{samba_depver}
Requires: libldb = %{samba_depver}

Provides: samba4-winbind-krb5-locator = %{samba_depver}
Obsoletes: samba4-winbind-krb5-locator < %{samba_depver}

Requires(post): %{_sbindir}/update-alternatives
Requires(postun): %{_sbindir}/update-alternatives
Requires(preun): %{_sbindir}/update-alternatives

Provides: bundled(libreplace) = %{samba_depver}

%description winbind-krb5-locator
The winbind krb5 locator is a plugin for the system kerberos library to allow
the local kerberos library to use the same KDC as samba and winbind use

%package winbind-modules
Summary: Samba winbind modules
Requires: %{name}-client-libs = %{samba_depver}
Requires: %{name}-libs = %{samba_depver}
%if %{with libwbclient}
Requires: libwbclient = %{samba_depver}
%endif
Requires: pam

Provides: bundled(libreplace) = %{samba_depver}

%description winbind-modules
The samba-winbind-modules package provides the NSS library and a PAM module
necessary to communicate to the Winbind Daemon

%if %{with winexe}
%package winexe
Summary: Samba Winexe Windows Binary
License: GPL-3.0-only
Requires: %{name}-client-libs = %{samba_depver}
Requires: %{name}-ndr-libs = %{samba_depver}
Requires: libldb = %{samba_depver}
Requires: libwbclient = %{samba_depver}

Provides: bundled(libreplace) = %{samba_depver}

%description winexe
Winexe is a Remote Windows-command executor
%endif

%if %{with clustering}
%package -n ctdb
Summary: A Clustered Database based on Samba's Trivial Database (TDB)

Requires: %{name}-ndr-libs = %{samba_depver}
Requires: %{name}-client-libs = %{samba_depver}
Requires: %{name}-winbind-clients = %{samba_depver}

Requires: coreutils
Requires: psmisc
Requires: sed
Requires: tdb-tools
Requires: gawk
Requires: procps-ng
Requires: net-tools
Requires: ethtool
Requires: iproute
Requires: iptables
Requires: util-linux

Requires(post): systemd-units
Requires(preun): systemd-units
Requires(postun): systemd-units

Provides: bundled(libreplace) = %{samba_depver}

%description -n ctdb
CTDB is a cluster implementation of the TDB database used by Samba and other
projects to store temporary data. If an application is already using TDB for
temporary data it is very easy to convert that application to be cluster aware
and use CTDB instead.

%if %{with pcp_pmda}

%package -n ctdb-pcp-pmda
Summary: CTDB PCP pmda support
Requires: ctdb = %{samba_depver}
Requires: pcp-libs
Requires: %{name}-client-libs = %{samba_depver}

%description -n ctdb-pcp-pmda
Performance Co-Pilot (PCP) support for CTDB

%endif

%if %{with etcd_mutex}

%package -n ctdb-etcd-mutex
Summary: CTDB ETCD mutex helper
Requires: ctdb = %{samba_depver}
Requires: python3-etcd
BuildArch: noarch

%description -n ctdb-etcd-mutex
Support for using an existing ETCD cluster as a mutex helper for CTDB

%endif

%endif

%if %{with prometheus}

%package prometheus
Summary: SMB Prometheus exporter
Requires: samba = %{samba_depver}

%description prometheus
Support for exporting metrics via Prometheus

%endif

%package -n libldb
Summary: A schema-less, ldap like, API and database
License: LGPL-3.0-or-later
%if %{without includelibs}
Requires: libtalloc%{?_isa} >= %{talloc_version}
Requires: libtdb%{?_isa} >= %{tdb_version}
Requires: libtevent%{?_isa} >= %{tevent_version}
%endif

Obsoletes: libldb < 0:2.10
Provides: libldb = 0:2.10
Provides: libldb = %{samba_depver}

%description -n libldb
An extensible library that implements an LDAP like API to access remote LDAP
servers, or use local tdb databases.

%package -n libldb-devel
Summary: Developer tools for the LDB library
License: LGPL-3.0-or-later
Requires: libldb%{?_isa} = %{samba_depver}
%if %{without includelibs}
Requires: libtdb-devel%{?_isa} >= %{tdb_version}
Requires: libtalloc-devel%{?_isa} >= %{talloc_version}
Requires: libtevent-devel%{?_isa} >= %{tevent_version}
%endif

Obsoletes: libldb-devel < 0:2.10
Provides: libldb-devel = 0:2.10
Provides: libldb-devel = %{samba_depver}

%description -n libldb-devel
Header files needed to develop programs that link against the LDB library.

%package -n ldb-tools
Summary: Tools to manage LDB files
License: LGPL-3.0-or-later
Requires: libldb%{?_isa} = %{samba_depver}
Obsoletes: ldb-tools < 0:2.10
Provides: ldb-tools = %{samba_depver}

%description -n ldb-tools
Tools to manage LDB files

%package -n python3-ldb
Summary: Python bindings for the LDB library
License: LGPL-3.0-or-later
Requires: libldb%{?_isa} = %{samba_depver}
%if %{without includelibs}
Requires: python3-tdb%{?_isa} >= %{tdb_version}
%endif
Requires: samba-client-libs = %{samba_depver}
%{?python_provide:%python_provide python3-ldb}

Obsoletes: python3-ldb < 0:2.10
Provides: python3-ldb = %{samba_depver}
Obsoletes: python-ldb-devel-common < 2.10
Provides: python-ldb-devel-common = 2.10
Provides: python-ldb-devel-common = %{samba_depver}
Obsoletes: python3-ldb-devel < 2.10
Provides: python3-ldb-devel = 2.10
Provides: python3-ldb-devel = %{samba_depver}

%description -n python3-ldb
Python bindings for the LDB library

%prep
%oreon_sha256
echo '%{source1_hash}  %{SOURCE1}' | sha256sum -c -
test -z "%{source2_key_fpr}" || { f="%{SOURCE2}"; test -f "$f" || { echo "oreon: missing Source2 key $f" >&2; exit 1; }; fpr=$(GNUPGHOME=$(mktemp -d); export GNUPGHOME; trap 'rm -rf "$GNUPGHOME"' EXIT; gpg --batch --with-colons --import-options show-only --import "$f" 2>/dev/null | awk -F: '/^fpr:/ {print toupper($10); exit}'); test "$fpr" = "%{source2_key_fpr}" || { echo "oreon: Source2 key fingerprint mismatch" >&2; exit 1; }; }
gzip -dc %{SOURCE0} | %{gpgverify} --keyring='%{SOURCE2}' --signature='%{SOURCE1}' --data=-
%autosetup -n samba-%{version}%{pre_release} -p1

rm -rfv third_party/heimdal

%if %{with testsuite}
sed -i 's/#define WINBINDD_PRIV_SOCKET_SUBDIR.*/#define WINBINDD_PRIV_SOCKET_SUBDIR "wb_priv"/' nsswitch/winbind_struct_protocol.h
%endif

%build
%if %{with includelibs}
%global _talloc_lib ,talloc,pytalloc,pytalloc-util
%global _tevent_lib ,tevent,pytevent
%global _tdb_lib ,tdb,pytdb
%else
%global _talloc_lib ,!talloc,!pytalloc,!pytalloc-util
%global _tevent_lib ,!tevent,!pytevent
%global _tdb_lib ,!tdb,!pytdb
%endif

%global _samba_bundled_libraries !popt%{_talloc_lib}%{_tevent_lib}%{_tdb_lib}

%global _samba_idmap_modules idmap_ad,idmap_rid,idmap_ldap,idmap_hash,idmap_tdb2
%global _samba_pdb_modules pdb_tdbsam,pdb_ldap,pdb_smbpasswd,pdb_wbc_sam,pdb_samba4

%if %{with testsuite}
%global _samba_auth_modules auth_wbc,auth_unix,auth_server,auth_samba4,auth_skel
%global _samba_vfs_modules vfs_dfs_samba4,vfs_fake_dfq
%else
%global _samba_auth_modules auth_wbc,auth_unix,auth_server,auth_samba4
%global _samba_vfs_modules vfs_dfs_samba4
%endif

%global _samba_modules %{_samba_idmap_modules},%{_samba_pdb_modules},%{_samba_auth_modules},%{_samba_vfs_modules}

%global _libsmbclient %nil
%global _libwbclient %nil

%if %{without libsmbclient}
%global _libsmbclient smbclient,
%endif

%if %{without libwbclient}
%global _libwbclient wbclient,
%endif

%global _default_private_libraries !ldb,!dcerpc-samr,!samba-policy,!tevent-util,!dcerpc,!samba-hostconfig,!samba-credentials,!dcerpc_server,!samdb,
%global _samba_private_libraries %{_default_private_libraries}%{_libsmbclient}%{_libwbclient}

export python_LDFLAGS="$(echo %{__global_ldflags} | sed -e 's/-Wl,-z,defs//g')"

export python_LDFLAGS="$(echo %{__global_ldflags} | sed -e 's/-Wl,-z,defs//g')"

%ifnarch i686 riscv64
export LDFLAGS="%{__global_ldflags} -fuse-ld=mold"
export python_LDFLAGS="$(echo ${LDFLAGS} | sed -e 's/-Wl,-z,defs//g')"
%endif

%if %{with ccache}
CCACHE="$(command -v ccache)"
if [ -n "${CCACHE}" ]; then
    ${CCACHE} -s
    export CC="${CCACHE} gcc"
fi
%endif

export PYTHONARCHDIR=%{python3_sitearch}
%configure \
        --enable-fhs \
        --with-piddir=/run \
        --with-sockets-dir=/run/samba \
        --with-modulesdir=%{_libdir}/samba \
        --with-pammodulesdir=%{_libdir}/security \
        --with-lockdir=/var/lib/samba/lock \
        --with-statedir=/var/lib/samba \
        --with-cachedir=/var/lib/samba \
        --disable-rpath-install \
        --with-shared-modules=%{_samba_modules} \
        --bundled-libraries=%{_samba_bundled_libraries} \
        --private-libraries=%{_samba_private_libraries} \
        --with-pam \
        --with-pie \
        --with-relro \
        --without-fam \
        --with-system-mitkrb5 \
        --with-experimental-mit-ad-dc \
%if %{without dc} && %{without testsuite}
        --without-ad-dc \
%endif
%if %{without vfs_glusterfs}
        --disable-glusterfs \
%endif
%if %{with clustering}
        --with-cluster-support \
%endif
%if %{with testsuite}
        --enable-selftest \
%endif
%if %{with pcp_pmda}
        --enable-pmda \
%endif
%if %{with etcd_mutex}
        --enable-etcd-reclock \
%endif
%if %{with prometheus}
        --with-prometheus-exporter \
%endif
%if %{with varlink}
        --with-systemd-userdb \
%endif
        --with-profiling-data \
        --with-systemd \
        --with-quotas \
        --with-ratelimitd \
        --systemd-install-services \
        --with-systemddir=/usr/lib/systemd/system \
        --systemd-smb-extra=%{_systemd_extra} \
        --systemd-nmb-extra=%{_systemd_extra} \
        --systemd-winbind-extra=%{_systemd_extra} \
%if %{with clustering}
        --systemd-ctdb-extra=%{_systemd_extra} \
%endif
        --systemd-samba-extra=%{_systemd_extra}

%{__make} %{?_smp_mflags} %{_make_verbose}

pushd pidl
%__perl Makefile.PL PREFIX=%{_prefix}

%make_build
popd

pushd lib/ldb
doxygen Doxyfile
popd

%install
%if !%{with testsuite}
%{__make} %{?_smp_mflags} %{_make_verbose} install DESTDIR=%{buildroot}

install -d -m 0755 %{buildroot}/usr/{sbin,bin}
install -d -m 0755 %{buildroot}%{_libdir}/security
install -d -m 0755 %{buildroot}/var/lib/samba
install -d -m 0755 %{buildroot}/var/lib/samba/certs
install -d -m 0755 %{buildroot}/var/lib/samba/drivers
install -d -m 0755 %{buildroot}/var/lib/samba/lock
install -d -m 0755 %{buildroot}/var/lib/samba/private
install -d -m 0755 %{buildroot}/var/lib/samba/private/certs
install -d -m 0755 %{buildroot}/var/lib/samba/scripts
install -d -m 0755 %{buildroot}/var/lib/samba/sysvol
install -d -m 0755 %{buildroot}/var/lib/samba/usershares
install -d -m 0755 %{buildroot}/var/lib/samba/winbindd_privileged
install -d -m 0755 %{buildroot}/var/log/samba/old
install -d -m 0755 %{buildroot}/run/ctdb
install -d -m 0755 %{buildroot}/run/samba
install -d -m 0755 %{buildroot}/run/winbindd
install -d -m 0755 %{buildroot}/%{_libdir}/samba
install -d -m 0755 %{buildroot}/%{_libdir}/samba/ldb
install -d -m 0755 %{buildroot}/%{_libdir}/pkgconfig

touch %{buildroot}%{_libexecdir}/samba/cups_backend_smb

install -d -m 0755 %{buildroot}%{_sysconfdir}/logrotate.d
install -m 0644 %{SOURCE10} %{buildroot}%{_sysconfdir}/logrotate.d/samba

install -m 0644 %{SOURCE11} %{buildroot}%{_sysconfdir}/samba/smb.conf
install -m 0644 %{SOURCE12} %{buildroot}%{_sysconfdir}/samba/smb.conf.example
install -m 0644 %{SOURCE15} %{buildroot}%{_sysconfdir}/samba/usershares.conf

install -d -m 0755 %{buildroot}%{_sysconfdir}/security
install -m 0644 %{SOURCE13} %{buildroot}%{_sysconfdir}/security/pam_winbind.conf

install -d -m 0755 %{buildroot}%{_sysconfdir}/pam.d
install -m 0644 %{SOURCE14} %{buildroot}%{_sysconfdir}/pam.d/samba

echo 127.0.0.1 localhost > %{buildroot}%{_sysconfdir}/samba/lmhosts

install -d -m 0755 %{buildroot}%{_sysconfdir}/openldap/schema
install -m644 examples/LDAP/samba.schema %{buildroot}%{_sysconfdir}/openldap/schema/samba.schema

install -m 0744 packaging/printing/smbprint %{buildroot}%{_bindir}/smbprint

install -d -m 0755 %{buildroot}%{_tmpfilesdir}
echo "d /run/samba  755 root root" > %{buildroot}%{_tmpfilesdir}/samba.conf
%if %{with clustering}
echo "d /run/ctdb 755 root root" > %{buildroot}%{_tmpfilesdir}/ctdb.conf
%endif

install -d -m 0755 %{buildroot}%{_sysusersdir}
install -m 0644 %{SOURCE16} %{buildroot}%{_sysusersdir}/samba.conf
install -m 0644 %{SOURCE17} %{buildroot}%{_sysusersdir}/samba-usershares.conf
install -m 0644 %{SOURCE18} %{buildroot}%{_sysusersdir}/samba-winbind.conf

install -d -m 0755 %{buildroot}%{_sysconfdir}/sysconfig
install -m 0644 packaging/systemd/samba.sysconfig %{buildroot}%{_sysconfdir}/sysconfig/samba
%if %{with clustering}
cat > %{buildroot}%{_sysconfdir}/sysconfig/ctdb <<EOF
EOF

install -d -m 0755 %{buildroot}%{_sysconfdir}/ctdb
install -m 0644 ctdb/config/ctdb.conf %{buildroot}%{_sysconfdir}/ctdb/ctdb.conf
%endif

install -m 0644 %{SOURCE201} packaging/README.downgrade

install -d -m 0755 %{buildroot}%{_prefix}/lib/NetworkManager/dispatcher.d/
install -m 0755 packaging/NetworkManager/30-winbind-systemd \
            %{buildroot}%{_prefix}/lib/NetworkManager/dispatcher.d/30-winbind

install -d -m 0755 %{buildroot}%{_libdir}/krb5/plugins/libkrb5
touch %{buildroot}%{_libdir}/krb5/plugins/libkrb5/winbind_krb5_locator.so

%if %{without dc} && %{without testsuite}
for i in \
    %{_mandir}/man8/samba.8 \
    %{_mandir}/man8/samba_downgrade_db.8 \
    %{_unitdir}/samba.service \
    ; do
    rm -f %{buildroot}$i
done
%endif

%if %{without vfs_glusterfs}
rm -f %{buildroot}%{_mandir}/man8/vfs_glusterfs.8*
%endif

rm -f %{buildroot}%{_mandir}/man8/vfs_ceph.8*
rm -f %{buildroot}%{_mandir}/man8/vfs_ceph_snapshots.8*
rm -f %{buildroot}%{_mandir}/man8/vfs_ceph_rgw.8*

/sbin/ldconfig -N -n %{buildroot}%{_libdir}

%if %{without dc} && %{without testsuite}
for f in samba/libsamba-python-private-samba.so; do
    rm -f %{buildroot}%{_libdir}/$f
done
%endif

%if %{with testsuite}
rm -f %{buildroot}%{_mandir}/man8/vfs_nfs4acl_xattr.8*
%endif

pushd pidl
%{__make} DESTDIR=%{buildroot} install_vendor

rm -f %{buildroot}%{perl_archlib}/perllocal.pod
rm -f %{buildroot}%{perl_archlib}/vendor_perl/auto/Parse/Pidl/.packlist

rm -rf %{buildroot}%{perl_vendorlib}/Parse/Yapp
popd

cp -a lib/ldb/apidocs/man/* %{buildroot}%{_mandir}
rm -f %{buildroot}%{_mandir}/man3/_*
rm -f %{buildroot}%{_mandir}/man3/PyLdb*

%if %{with clustering}
touch %{buildroot}%{_libexecdir}/ctdb/statd_callout

rm -f %{buildroot}%{_sysconfdir}/ctdb/statd-callout
%endif

%endif
oreon_split_args=(
  "nodevel"
  "skip:%{_libexecdir}/samba/cups_backend_smb"
  "skip:%{_libdir}/krb5/plugins/libkrb5/winbind_krb5_locator.so"
  "skip:%{_sysconfdir}/sysconfig/ctdb"
  "skip:%{_sysconfdir}/ctdb/statd-callout"
  "config:%{_sysconfdir}/pam.d/samba"
  "config:%{_sysconfdir}/logrotate.d/samba"
  "config:%{_sysconfdir}/samba/smb.conf"
  "config:%{_sysconfdir}/samba/lmhosts"
  "config:%{_sysconfdir}/sysconfig/samba"
  "config:%{_sysconfdir}/samba/usershares.conf"
  "config:%{_sysconfdir}/security/pam_winbind.conf"
  "config:%{_sysconfdir}/ctdb/ctdb.conf"
  "config:%{_sysconfdir}/ctdb/notify.sh"
  "config:%{_sysconfdir}/ctdb/debug-hung-script.sh"
  "config:%{_sysconfdir}/ctdb/ctdb-backup-persistent-tdbs.sh"
  "config:%{_sysconfdir}/ctdb/ctdb-crash-cleanup.sh"
  "config:%{_sysconfdir}/ctdb/debug_locks.sh"
  "config:%{_sysconfdir}/ctdb/nfs-checks.d/00.portmapper.check"
  "config:%{_sysconfdir}/ctdb/nfs-checks.d/10.status.check"
  "config:%{_sysconfdir}/ctdb/nfs-checks.d/20.nfs.check"
  "config:%{_sysconfdir}/ctdb/nfs-checks.d/30.nlockmgr.check"
  "config:%{_sysconfdir}/ctdb/nfs-checks.d/40.mountd.check"
  "config:%{_sysconfdir}/ctdb/nfs-checks.d/50.rquotad.check"
  "config-replace:%{_sysconfdir}/openldap/schema/samba.schema"
  "attr(0700,root,root):%{_libexecdir}/samba/smbspool_krb5_wrapper"
  "attr(755,root,root):%{_bindir}/pidl"
  "attr(644,root,root):%{perl_vendorlib}/Parse/Pidl.pm"
  "attr(644,root,root):%{perl_vendorlib}/Parse/Pidl/Base.pm"
  "attr(644,root,root):%{perl_vendorlib}/Parse/Pidl/CUtil.pm"
  "attr(644,root,root):%{perl_vendorlib}/Parse/Pidl/Samba4.pm"
  "attr(644,root,root):%{perl_vendorlib}/Parse/Pidl/Expr.pm"
  "attr(644,root,root):%{perl_vendorlib}/Parse/Pidl/ODL.pm"
  "attr(644,root,root):%{perl_vendorlib}/Parse/Pidl/Typelist.pm"
  "attr(644,root,root):%{perl_vendorlib}/Parse/Pidl/IDL.pm"
  "attr(644,root,root):%{perl_vendorlib}/Parse/Pidl/Compat.pm"
  "attr(644,root,root):%{perl_vendorlib}/Parse/Pidl/Wireshark/Conformance.pm"
  "attr(644,root,root):%{perl_vendorlib}/Parse/Pidl/Wireshark/NDR.pm"
  "attr(644,root,root):%{perl_vendorlib}/Parse/Pidl/Dump.pm"
  "attr(644,root,root):%{perl_vendorlib}/Parse/Pidl/Samba3/ServerNDR.pm"
  "attr(644,root,root):%{perl_vendorlib}/Parse/Pidl/Samba3/ClientNDR.pm"
  "attr(644,root,root):%{perl_vendorlib}/Parse/Pidl/Samba3/Template.pm"
  "attr(644,root,root):%{perl_vendorlib}/Parse/Pidl/Samba4/Header.pm"
  "attr(644,root,root):%{perl_vendorlib}/Parse/Pidl/Samba4/COM/Header.pm"
  "attr(644,root,root):%{perl_vendorlib}/Parse/Pidl/Samba4/COM/Proxy.pm"
  "attr(644,root,root):%{perl_vendorlib}/Parse/Pidl/Samba4/COM/Stub.pm"
  "attr(644,root,root):%{perl_vendorlib}/Parse/Pidl/Samba4/Python.pm"
  "attr(644,root,root):%{perl_vendorlib}/Parse/Pidl/Samba4/Template.pm"
  "attr(644,root,root):%{perl_vendorlib}/Parse/Pidl/Samba4/NDR/Server.pm"
  "attr(644,root,root):%{perl_vendorlib}/Parse/Pidl/Samba4/NDR/ServerCompat.pm"
  "attr(644,root,root):%{perl_vendorlib}/Parse/Pidl/Samba4/NDR/Client.pm"
  "attr(644,root,root):%{perl_vendorlib}/Parse/Pidl/Samba4/NDR/Parser.pm"
  "attr(644,root,root):%{perl_vendorlib}/Parse/Pidl/Samba4/TDR.pm"
  "attr(644,root,root):%{perl_vendorlib}/Parse/Pidl/NDR.pm"
  "attr(644,root,root):%{perl_vendorlib}/Parse/Pidl/Util.pm"
  "attr(644,root,root):%{_mandir}/man1/pidl.1*"
  "attr(644,root,root):%{_mandir}/man3/Parse::Pidl::Dump.3pm*"
  "attr(644,root,root):%{_mandir}/man3/Parse::Pidl::NDR.3pm*"
  "attr(644,root,root):%{_mandir}/man3/Parse::Pidl::Util.3pm*"
  "attr(644,root,root):%{_mandir}/man3/Parse::Pidl::Wireshark::Conformance.3pm*"
  "attr(644,root,root):%{_mandir}/man3/Parse::Pidl::Wireshark::NDR.3pm*"
  "main:%{_bindir}/smbstatus"
  "main:%{_sbindir}/eventlogadm"
  "main:%{_sbindir}/nmbd"
  "main:%{_sbindir}/smbd"
  "main:%{_libdir}/samba/libdfs-server-ad-private-samba.so"
  "main:%{_libdir}/samba/auth/unix.so"
  "main:%{_libdir}/samba/vfs/acl_tdb.so"
  "main:%{_libdir}/samba/vfs/acl_xattr.so"
  "main:%{_libdir}/samba/vfs/aio_fork.so"
  "main:%{_libdir}/samba/vfs/aio_pthread.so"
  "main:%{_libdir}/samba/vfs/aio_ratelimit.so"
  "main:%{_libdir}/samba/vfs/audit.so"
  "main:%{_libdir}/samba/vfs/btrfs.so"
  "main:%{_libdir}/samba/vfs/cap.so"
  "main:%{_libdir}/samba/vfs/catia.so"
  "main:%{_libdir}/samba/vfs/commit.so"
  "main:%{_libdir}/samba/vfs/crossrename.so"
  "main:%{_libdir}/samba/vfs/default_quota.so"
  "main:%{_libdir}/samba/vfs/dfs_samba4.so"
  "main:%{_libdir}/samba/vfs/dirsort.so"
  "main:%{_libdir}/samba/vfs/expand_msdfs.so"
  "main:%{_libdir}/samba/vfs/extd_audit.so"
  "main:%{_libdir}/samba/vfs/fake_perms.so"
  "main:%{_libdir}/samba/vfs/fileid.so"
  "main:%{_libdir}/samba/vfs/fruit.so"
  "main:%{_libdir}/samba/vfs/full_audit.so"
  "main:%{_libdir}/samba/vfs/gpfs.so"
  "main:%{_libdir}/samba/vfs/glusterfs_fuse.so"
  "main:%{_libdir}/samba/vfs/linux_xfs_sgid.so"
  "main:%{_libdir}/samba/vfs/media_harmony.so"
  "main:%{_libdir}/samba/vfs/offline.so"
  "main:%{_libdir}/samba/vfs/preopen.so"
  "main:%{_libdir}/samba/vfs/readahead.so"
  "main:%{_libdir}/samba/vfs/readonly.so"
  "main:%{_libdir}/samba/vfs/recycle.so"
  "main:%{_libdir}/samba/vfs/shadow_copy.so"
  "main:%{_libdir}/samba/vfs/shadow_copy2.so"
  "main:%{_libdir}/samba/vfs/shell_snap.so"
  "main:%{_libdir}/samba/vfs/snapper.so"
  "main:%{_libdir}/samba/vfs/streams_depot.so"
  "main:%{_libdir}/samba/vfs/streams_xattr.so"
  "main:%{_libdir}/samba/vfs/syncops.so"
  "main:%{_libdir}/samba/vfs/time_audit.so"
  "main:%{_libdir}/samba/vfs/unityed_media.so"
  "main:%{_libdir}/samba/vfs/virusfilter.so"
  "main:%{_libdir}/samba/vfs/widelinks.so"
  "main:%{_libdir}/samba/vfs/worm.so"
  "main:%{_libdir}/samba/vfs/xattr_tdb.so"
  "main:%{_libexecdir}/samba/samba-bgqd"
  "main:%{_datadir}/samba/mdssvc/elasticsearch_mappings.json"
  "main:%{_unitdir}/nmb.service"
  "main:%{_unitdir}/smb.service"
  "main:%{_unitdir}/samba-bgqd.service"
  "main:%{_sysconfdir}/openldap/schema/samba.schema"
  "main:%{_sysconfdir}/pam.d/samba"
  "main:%{_mandir}/man1/smbstatus.1*"
  "main:%{_mandir}/man8/eventlogadm.8*"
  "main:%{_mandir}/man8/samba-bgqd.8*"
  "main:%{_mandir}/man8/smbd.8*"
  "main:%{_mandir}/man8/nmbd.8*"
  "main:%{_mandir}/man8/vfs_acl_tdb.8*"
  "main:%{_mandir}/man8/vfs_acl_xattr.8*"
  "main:%{_mandir}/man8/vfs_aio_fork.8*"
  "main:%{_mandir}/man8/vfs_aio_pthread.8*"
  "main:%{_mandir}/man8/vfs_aio_ratelimit.8*"
  "main:%{_mandir}/man8/vfs_audit.8*"
  "main:%{_mandir}/man8/vfs_btrfs.8*"
  "main:%{_mandir}/man8/vfs_cap.8*"
  "main:%{_mandir}/man8/vfs_catia.8*"
  "main:%{_mandir}/man8/vfs_commit.8*"
  "main:%{_mandir}/man8/vfs_crossrename.8*"
  "main:%{_mandir}/man8/vfs_default_quota.8*"
  "main:%{_mandir}/man8/vfs_dirsort.8*"
  "main:%{_mandir}/man8/vfs_expand_msdfs.8*"
  "main:%{_mandir}/man8/vfs_extd_audit.8*"
  "main:%{_mandir}/man8/vfs_fake_perms.8*"
  "main:%{_mandir}/man8/vfs_fileid.8*"
  "main:%{_mandir}/man8/vfs_fruit.8*"
  "main:%{_mandir}/man8/vfs_full_audit.8*"
  "main:%{_mandir}/man8/vfs_gpfs.8*"
  "main:%{_mandir}/man8/vfs_glusterfs_fuse.8*"
  "main:%{_mandir}/man8/vfs_linux_xfs_sgid.8*"
  "main:%{_mandir}/man8/vfs_media_harmony.8*"
  "main:%{_mandir}/man8/vfs_offline.8*"
  "main:%{_mandir}/man8/vfs_preopen.8*"
  "main:%{_mandir}/man8/vfs_readahead.8*"
  "main:%{_mandir}/man8/vfs_readonly.8*"
  "main:%{_mandir}/man8/vfs_recycle.8*"
  "main:%{_mandir}/man8/vfs_shadow_copy.8*"
  "main:%{_mandir}/man8/vfs_shadow_copy2.8*"
  "main:%{_mandir}/man8/vfs_shell_snap.8*"
  "main:%{_mandir}/man8/vfs_snapper.8*"
  "main:%{_mandir}/man8/vfs_streams_depot.8*"
  "main:%{_mandir}/man8/vfs_streams_xattr.8*"
  "main:%{_mandir}/man8/vfs_syncops.8*"
  "main:%{_mandir}/man8/vfs_time_audit.8*"
  "main:%{_mandir}/man8/vfs_unityed_media.8*"
  "main:%{_mandir}/man8/vfs_virusfilter.8*"
  "main:%{_mandir}/man8/vfs_widelinks.8*"
  "main:%{_mandir}/man8/vfs_worm.8*"
  "main:%{_mandir}/man8/vfs_xattr_tdb.8*"
  "opt:client:%{_bindir}/cifsdd"
  "opt:client:%{_bindir}/dbwrap_tool"
  "opt:client:%{_bindir}/dumpmscat"
  "opt:client:%{_bindir}/mvxattr"
  "opt:client:%{_bindir}/mdsearch"
  "opt:client:%{_bindir}/nmblookup"
  "opt:client:%{_bindir}/oLschema2ldif"
  "opt:client:%{_bindir}/regdiff"
  "opt:client:%{_bindir}/regpatch"
  "opt:client:%{_bindir}/regshell"
  "opt:client:%{_bindir}/regtree"
  "opt:client:%{_bindir}/rpcclient"
  "opt:client:%{_bindir}/samba-regedit"
  "opt:client:%{_bindir}/sharesec"
  "opt:client:%{_bindir}/smbcacls"
  "opt:client:%{_bindir}/smbclient"
  "opt:client:%{_bindir}/smbcquotas"
  "opt:client:%{_bindir}/smbget"
  "opt:client:%{_bindir}/smbprint"
  "opt:client:%{_bindir}/smbspool"
  "opt:client:%{_bindir}/smbtar"
  "opt:client:%{_bindir}/smbtree"
  "opt:client:%{_bindir}/wspsearch"
  "opt:client:%{_mandir}/man1/dbwrap_tool.1*"
  "opt:client:%{_mandir}/man1/nmblookup.1*"
  "opt:client:%{_mandir}/man1/oLschema2ldif.1*"
  "opt:client:%{_mandir}/man1/regdiff.1*"
  "opt:client:%{_mandir}/man1/regpatch.1*"
  "opt:client:%{_mandir}/man1/regshell.1*"
  "opt:client:%{_mandir}/man1/regtree.1*"
  "opt:client:%{_mandir}/man1/log2pcap.1*"
  "opt:client:%{_mandir}/man1/mdsearch.1*"
  "opt:client:%{_mandir}/man1/mvxattr.1*"
  "opt:client:%{_mandir}/man1/rpcclient.1*"
  "opt:client:%{_mandir}/man1/sharesec.1*"
  "opt:client:%{_mandir}/man1/smbcacls.1*"
  "opt:client:%{_mandir}/man1/smbclient.1*"
  "opt:client:%{_mandir}/man1/smbcquotas.1*"
  "opt:client:%{_mandir}/man1/smbget.1*"
  "opt:client:%{_mandir}/man1/smbtar.1*"
  "opt:client:%{_mandir}/man1/smbtree.1*"
  "opt:client:%{_mandir}/man1/wspsearch.1*"
  "opt:client:%{_mandir}/man7/traffic_learner.7.*"
  "opt:client:%{_mandir}/man7/traffic_replay.7.*"
  "opt:client:%{_mandir}/man8/cifsdd.8.*"
  "opt:client:%{_mandir}/man8/samba-regedit.8*"
  "opt:client:%{_mandir}/man8/smbspool.8*"
  "opt:client:%{_bindir}/ldbadd"
  "opt:client:%{_bindir}/ldbdel"
  "opt:client:%{_bindir}/ldbedit"
  "opt:client:%{_bindir}/ldbmodify"
  "opt:client:%{_bindir}/ldbrename"
  "opt:client:%{_bindir}/ldbsearch"
  "opt:client:%{_bindir}/tdbbackup"
  "opt:client:%{_bindir}/tdbdump"
  "opt:client:%{_bindir}/tdbrestore"
  "opt:client:%{_bindir}/tdbtool"
  "opt:client:%{_mandir}/man1/ldbadd.1.gz"
  "opt:client:%{_mandir}/man1/ldbdel.1.gz"
  "opt:client:%{_mandir}/man1/ldbedit.1.gz"
  "opt:client:%{_mandir}/man1/ldbmodify.1.gz"
  "opt:client:%{_mandir}/man1/ldbrename.1.gz"
  "opt:client:%{_mandir}/man1/ldbsearch.1.gz"
  "opt:client:%{_mandir}/man8/tdbbackup.8.gz"
  "opt:client:%{_mandir}/man8/tdbdump.8.gz"
  "opt:client:%{_mandir}/man8/tdbrestore.8.gz"
  "opt:client:%{_mandir}/man8/tdbtool.8.gz"
  "opt:core-libs:%{_libdir}/samba/libreplace-private-samba.so"
  "opt:core-libs:%{_libdir}/samba/libsocket-blocking-private-samba.so"
  "opt:core-libs:%{_libdir}/samba/libsys-rw-private-samba.so"
  "opt:core-libs:%{_libdir}/samba/libtime-basic-private-samba.so"
  "opt:core-libs:%{_libdir}/samba/libsamba-debug-private-samba.so"
  "opt:core-libs:%{_libdir}/samba/libserver-role-private-samba.so"
  "opt:core-libs:%{_libdir}/libsamba-errors.so.%{libsamba_errors_so_version}*"
  "opt:core-libs:%{_libdir}/samba/libgenrand-private-samba.so"
  "opt:core-libs:%{_libdir}/libsamba-util.so.%{libsamba_util_so_version}*"
  "opt:core-libs:%{_libdir}/libtevent-util.so.%{libtevent_util_so_version}*"
  "opt:ndr-libs:%{_libdir}/libndr.so.%{libndr_so_version}*"
  "opt:ndr-libs:%{_libdir}/samba/libutil-setid-private-samba.so"
  "opt:ndr-libs:%{_libdir}/samba/libutil-tdb-private-samba.so"
  "opt:ndr-libs:%{_libdir}/samba/libiov-buf-private-samba.so"
  "opt:ndr-libs:%{_libdir}/samba/libstable-sort-private-samba.so"
  "opt:ndr-libs:%{_libdir}/samba/libtalloc-report-private-samba.so"
  "opt:ndr-libs:%{_libdir}/samba/libtalloc-report-printf-private-samba.so"
  "opt:ndr-libs:%{_libdir}/samba/libflag-mapping-private-samba.so"
  "opt:ndr-libs:%{_libdir}/samba/libinterfaces-private-samba.so"
  "opt:ndr-libs:%{_libdir}/samba/libtdb-wrap-private-samba.so"
  "opt:ndr-libs:%{_libdir}/samba/libdbwrap-private-samba.so"
  "opt:ndr-libs:%{_libdir}/samba/libsamba3-util-private-samba.so"
  "opt:ndr-libs:%{_libdir}/samba/libutil-reg-private-samba.so"
  "opt:ndr-libs:%{_libdir}/samba/libsamba-security-private-samba.so"
  "opt:ndr-libs:%{_libdir}/libndr-nbt.so.%{libndr_nbt_so_version}*"
  "opt:ndr-libs:%{_libdir}/libndr-standard.so.%{libndr_standard_so_version}*"
  "opt:ndr-libs:%{_libdir}/libndr-krb5pac.so.%{libndr_krb5pac_so_version}*"
  "opt:client-libs:%{_libdir}/libdcerpc-binding.so.%{libdcerpc_binding_so_version}*"
  "opt:client-libs:%{_libdir}/libdcerpc-server-core.so.%{libdcerpc_server_core_so_version}*"
  "opt:client-libs:%{_libdir}/libdcerpc.so.%{libdcerpc_so_version}*"
  "opt:client-libs:%{_libdir}/libsamba-credentials.so.%{libsamba_credentials_so_version}*"
  "opt:client-libs:%{_libdir}/libsamba-hostconfig.so.%{libsamba_hostconfig_so_version}*"
  "opt:client-libs:%{_libdir}/libsamba-passdb.so.%{libsamba_passdb_so_version}*"
  "opt:client-libs:%{_libdir}/libsamdb.so.%{libsamdb_so_version}*"
  "opt:client-libs:%{_libdir}/libsmbconf.so.%{libsmbconf_so_version}*"
  "opt:client-libs:%{_libdir}/libsmbldap.so.%{libsmbldap_so_version}*"
  "opt:client-libs:%{_libdir}/samba/libCHARSET3-private-samba.so"
  "opt:client-libs:%{_libdir}/samba/libMESSAGING-SEND-private-samba.so"
  "opt:client-libs:%{_libdir}/samba/libaddns-private-samba.so"
  "opt:client-libs:%{_libdir}/samba/libads-private-samba.so"
  "opt:client-libs:%{_libdir}/samba/libasn1util-private-samba.so"
  "opt:client-libs:%{_libdir}/samba/libauthkrb5-private-samba.so"
  "opt:client-libs:%{_libdir}/samba/libcli-cldap-private-samba.so"
  "opt:client-libs:%{_libdir}/samba/libcli-ldap-common-private-samba.so"
  "opt:client-libs:%{_libdir}/samba/libcli-ldap-private-samba.so"
  "opt:client-libs:%{_libdir}/samba/libcli-nbt-private-samba.so"
  "opt:client-libs:%{_libdir}/samba/libcli-smb-common-private-samba.so"
  "opt:client-libs:%{_libdir}/samba/libcli-spoolss-private-samba.so"
  "opt:client-libs:%{_libdir}/samba/libcliauth-private-samba.so"
  "opt:client-libs:%{_libdir}/samba/libclidns-private-samba.so"
  "opt:client-libs:%{_libdir}/samba/libcluster-private-samba.so"
  "opt:client-libs:%{_libdir}/samba/libcmdline-contexts-private-samba.so"
  "opt:client-libs:%{_libdir}/samba/libcommon-auth-private-samba.so"
  "opt:client-libs:%{_libdir}/samba/libdcerpc-pkt-auth-private-samba.so"
  "opt:client-libs:%{_libdir}/samba/libdcerpc-samba-private-samba.so"
  "opt:client-libs:%{_libdir}/samba/libevents-private-samba.so"
  "opt:client-libs:%{_libdir}/samba/libgensec-private-samba.so"
  "opt:client-libs:%{_libdir}/samba/libgse-private-samba.so"
  "opt:client-libs:%{_libdir}/samba/libhttp-private-samba.so"
  "opt:client-libs:%{_libdir}/samba/libkrb5samba-private-samba.so"
  "opt:client-libs:%{_libdir}/samba/libldbsamba-private-samba.so"
  "opt:client-libs:%{_libdir}/samba/liblibcli-lsa3-private-samba.so"
  "opt:client-libs:%{_libdir}/samba/liblibcli-netlogon3-private-samba.so"
  "opt:client-libs:%{_libdir}/samba/liblibsmb-private-samba.so"
  "opt:client-libs:%{_libdir}/samba/libmessages-dgm-private-samba.so"
  "opt:client-libs:%{_libdir}/samba/libmessages-util-private-samba.so"
  "opt:client-libs:%{_libdir}/samba/libmscat-private-samba.so"
  "opt:client-libs:%{_libdir}/samba/libmsghdr-private-samba.so"
  "opt:client-libs:%{_libdir}/samba/libmsrpc3-private-samba.so"
  "opt:client-libs:%{_libdir}/samba/libndr-samba-private-samba.so"
  "opt:client-libs:%{_libdir}/samba/libndr-samba4-private-samba.so"
  "opt:client-libs:%{_libdir}/samba/libnetif-private-samba.so"
  "opt:client-libs:%{_libdir}/samba/libnpa-tstream-private-samba.so"
  "opt:client-libs:%{_libdir}/samba/libquic-private-samba.so"
  "opt:client-libs:%{_libdir}/samba/libregistry-private-samba.so"
  "opt:client-libs:%{_libdir}/samba/libsamba-cluster-support-private-samba.so"
  "opt:client-libs:%{_libdir}/samba/libsamba-modules-private-samba.so"
  "opt:client-libs:%{_libdir}/samba/libsamba-security-trusts-private-samba.so"
  "opt:client-libs:%{_libdir}/samba/libsamba-sockets-private-samba.so"
  "opt:client-libs:%{_libdir}/samba/libsamdb-common-private-samba.so"
  "opt:client-libs:%{_libdir}/samba/libsecrets3-private-samba.so"
  "opt:client-libs:%{_libdir}/samba/libserver-id-db-private-samba.so"
  "opt:client-libs:%{_libdir}/samba/libsmbclient-raw-private-samba.so"
  "opt:client-libs:%{_libdir}/samba/libsmbd-shim-private-samba.so"
  "opt:client-libs:%{_libdir}/samba/libcmdline-private-samba.so"
  "opt:client-libs:%{_libdir}/samba/pdb/smbpasswd.so"
  "opt:client-libs:%{_libdir}/samba/pdb/tdbsam.so"
  "opt:client-libs:%{_libdir}/samba/libwbclient.so.*"
  "opt:client-libs:%{_libdir}/samba/libsmbclient.so.%{libsmbclient_so_version}*"
  "opt:client-libs:%{_mandir}/man7/libsmbclient.7*"
  "opt:client-libs:%{_libdir}/samba/libldb-*.so"
  "opt:client-libs:%{_libdir}/samba/libtalloc-private-samba.so"
  "opt:client-libs:%{_libdir}/samba/libtdb-private-samba.so"
  "opt:client-libs:%{_libdir}/samba/libtevent-private-samba.so"
  "opt:client-libs:%{_mandir}/man3/ldb.3.gz"
  "opt:client-libs:%{_mandir}/man3/talloc.3.gz"
  "opt:common:%{_tmpfilesdir}/samba.conf"
  "opt:common:%{_sysusersdir}/samba.conf"
  "opt:common:%{_sysconfdir}/logrotate.d/samba"
  "opt:common:%{_sysconfdir}/samba/smb.conf"
  "opt:common:%{_sysconfdir}/samba/smb.conf.example"
  "opt:common:%{_sysconfdir}/samba/lmhosts"
  "opt:common:%{_sysconfdir}/sysconfig/samba"
  "opt:common:%{_mandir}/man5/lmhosts.5*"
  "opt:common:%{_mandir}/man5/smb.conf.5*"
  "opt:common:%{_mandir}/man5/smbpasswd.5*"
  "opt:common:%{_mandir}/man7/samba.7*"
  "opt:common-tools:%{_bindir}/net"
  "opt:common-tools:%{_bindir}/pdbedit"
  "opt:common-tools:%{_bindir}/profiles"
  "opt:common-tools:%{_bindir}/samba-log-parser"
  "opt:common-tools:%{_bindir}/smbcontrol"
  "opt:common-tools:%{_bindir}/smbpasswd"
  "opt:common-tools:%{_bindir}/testparm"
  "opt:common-tools:%{_mandir}/man1/profiles.1*"
  "opt:common-tools:%{_mandir}/man1/samba-log-parser.1*"
  "opt:common-tools:%{_mandir}/man1/smbcontrol.1*"
  "opt:common-tools:%{_mandir}/man1/testparm.1*"
  "opt:common-tools:%{_mandir}/man8/net.8*"
  "opt:common-tools:%{_mandir}/man8/pdbedit.8*"
  "opt:common-tools:%{_mandir}/man8/smbpasswd.8*"
  "opt:common-tools:%{_datadir}/locale/*/LC_MESSAGES/net.mo"
  "opt:tools:%{_bindir}/samba-tool"
  "opt:tools:%{_mandir}/man8/samba-tool.8*"
  "opt:dcerpc:%{_libexecdir}/samba/samba-dcerpcd"
  "opt:dcerpc:%{_libexecdir}/samba/rpcd_classic"
  "opt:dcerpc:%{_libexecdir}/samba/rpcd_epmapper"
  "opt:dcerpc:%{_libexecdir}/samba/rpcd_fsrvp"
  "opt:dcerpc:%{_libexecdir}/samba/rpcd_lsad"
  "opt:dcerpc:%{_libexecdir}/samba/rpcd_mdssvc"
  "opt:dcerpc:%{_libexecdir}/samba/rpcd_spoolss"
  "opt:dcerpc:%{_libexecdir}/samba/rpcd_winreg"
  "opt:dcerpc:%{_libexecdir}/samba/rpcd_witness"
  "opt:dcerpc:%{_mandir}/man8/samba-dcerpcd.8*"
  "opt:dc:%{_unitdir}/samba.service"
  "opt:dc:%{_sbindir}/samba"
  "opt:dc:%{_sbindir}/samba_dnsupdate"
  "opt:dc:%{_sbindir}/samba_downgrade_db"
  "opt:dc:%{_sbindir}/samba_kcc"
  "opt:dc:%{_sbindir}/samba_spnupdate"
  "opt:dc:%{_sbindir}/samba_upgradedns"
  "opt:dc:%{_libdir}/krb5/plugins/kdb/samba.so"
  "opt:dc:%{_libdir}/samba/auth/samba4.so"
  "opt:dc:%{_libdir}/samba/gensec/krb5.so"
  "opt:dc:%{_libdir}/samba/ldb/acl.so"
  "opt:dc:%{_libdir}/samba/ldb/aclread.so"
  "opt:dc:%{_libdir}/samba/ldb/anr.so"
  "opt:dc:%{_libdir}/samba/ldb/audit_log.so"
  "opt:dc:%{_libdir}/samba/ldb/count_attrs.so"
  "opt:dc:%{_libdir}/samba/ldb/descriptor.so"
  "opt:dc:%{_libdir}/samba/ldb/dirsync.so"
  "opt:dc:%{_libdir}/samba/ldb/dns_notify.so"
  "opt:dc:%{_libdir}/samba/ldb/dsdb_notification.so"
  "opt:dc:%{_libdir}/samba/ldb/encrypted_secrets.so"
  "opt:dc:%{_libdir}/samba/ldb/extended_dn_in.so"
  "opt:dc:%{_libdir}/samba/ldb/extended_dn_out.so"
  "opt:dc:%{_libdir}/samba/ldb/extended_dn_store.so"
  "opt:dc:%{_libdir}/samba/ldb/group_audit_log.so"
  "opt:dc:%{_libdir}/samba/ldb/instancetype.so"
  "opt:dc:%{_libdir}/samba/ldb/lazy_commit.so"
  "opt:dc:%{_libdir}/samba/ldb/linked_attributes.so"
  "opt:dc:%{_libdir}/samba/ldb/new_partition.so"
  "opt:dc:%{_libdir}/samba/ldb/objectclass.so"
  "opt:dc:%{_libdir}/samba/ldb/objectclass_attrs.so"
  "opt:dc:%{_libdir}/samba/ldb/objectguid.so"
  "opt:dc:%{_libdir}/samba/ldb/operational.so"
  "opt:dc:%{_libdir}/samba/ldb/paged_results.so"
  "opt:dc:%{_libdir}/samba/ldb/partition.so"
  "opt:dc:%{_libdir}/samba/ldb/password_hash.so"
  "opt:dc:%{_libdir}/samba/ldb/ranged_results.so"
  "opt:dc:%{_libdir}/samba/ldb/repl_meta_data.so"
  "opt:dc:%{_libdir}/samba/ldb/resolve_oids.so"
  "opt:dc:%{_libdir}/samba/ldb/rootdse.so"
  "opt:dc:%{_libdir}/samba/ldb/samba3sam.so"
  "opt:dc:%{_libdir}/samba/ldb/samba3sid.so"
  "opt:dc:%{_libdir}/samba/ldb/samba_dsdb.so"
  "opt:dc:%{_libdir}/samba/ldb/samba_secrets.so"
  "opt:dc:%{_libdir}/samba/ldb/samldb.so"
  "opt:dc:%{_libdir}/samba/ldb/schema_data.so"
  "opt:dc:%{_libdir}/samba/ldb/schema_load.so"
  "opt:dc:%{_libdir}/samba/ldb/secrets_tdb_sync.so"
  "opt:dc:%{_libdir}/samba/ldb/show_deleted.so"
  "opt:dc:%{_libdir}/samba/ldb/subtree_delete.so"
  "opt:dc:%{_libdir}/samba/ldb/subtree_rename.so"
  "opt:dc:%{_libdir}/samba/ldb/tombstone_reanimate.so"
  "opt:dc:%{_libdir}/samba/ldb/trust_notify.so"
  "opt:dc:%{_libdir}/samba/ldb/unique_object_sids.so"
  "opt:dc:%{_libdir}/samba/ldb/update_keytab.so"
  "opt:dc:%{_libdir}/samba/ldb/vlv.so"
  "opt:dc:%{_libdir}/samba/ldb/wins_ldb.so"
  "opt:dc:%{_libdir}/samba/vfs/posix_eadb.so"
  "opt:dc:%{_mandir}/man8/samba.8*"
  "opt:dc:%{_mandir}/man8/samba_downgrade_db.8*"
  "opt:dc:%{_datadir}/samba/admx/GNOME_Settings.admx"
  "opt:dc:%{_datadir}/samba/admx/samba.admx"
  "opt:dc:%{_datadir}/samba/admx/en-US/GNOME_Settings.adml"
  "opt:dc:%{_datadir}/samba/admx/en-US/samba.adml"
  "opt:dc:%{_datadir}/samba/admx/ru-RU/GNOME_Settings.adml"
  "opt:dc-provision:%{_datadir}/samba/setup"
  "opt:dc-libs:%{_libdir}/libsamba-policy.so.%{libsamba_policy_so_version}*"
  "opt:dc-libs:%{_libdir}/samba/libauth4-private-samba.so"
  "opt:dc-libs:%{_libdir}/samba/libsamba-net-private-samba.so"
  "opt:dc-libs:%{_libdir}/samba/libdb-glue-private-samba.so"
  "opt:dc-libs:%{_libdir}/samba/libpac-private-samba.so"
  "opt:dc-libs:%{_libdir}/samba/libprocess-model-private-samba.so"
  "opt:dc-libs:%{_libdir}/samba/libservice-private-samba.so"
  "opt:dc-libs:%{_libdir}/samba/process_model/prefork.so"
  "opt:dc-libs:%{_libdir}/samba/process_model/standard.so"
  "opt:dc-libs:%{_libdir}/samba/service/cldap.so"
  "opt:dc-libs:%{_libdir}/samba/service/dcerpc.so"
  "opt:dc-libs:%{_libdir}/samba/service/dns.so"
  "opt:dc-libs:%{_libdir}/samba/service/dns_update.so"
  "opt:dc-libs:%{_libdir}/samba/service/drepl.so"
  "opt:dc-libs:%{_libdir}/samba/service/ft_scanner.so"
  "opt:dc-libs:%{_libdir}/samba/service/kcc.so"
  "opt:dc-libs:%{_libdir}/samba/service/kdc.so"
  "opt:dc-libs:%{_libdir}/samba/service/ldap.so"
  "opt:dc-libs:%{_libdir}/samba/service/nbtd.so"
  "opt:dc-libs:%{_libdir}/samba/service/ntp_signd.so"
  "opt:dc-libs:%{_libdir}/samba/service/s3fs.so"
  "opt:dc-libs:%{_libdir}/samba/service/winbindd.so"
  "opt:dc-libs:%{_libdir}/samba/service/wrepl.so"
  "opt:dc-libs:%{_libdir}/libdcerpc-server.so.*"
  "opt:dc-libs:%{_libdir}/samba/libad-claims-private-samba.so"
  "opt:dc-libs:%{_libdir}/samba/libauthn-policy-util-private-samba.so"
  "opt:dc-libs:%{_libdir}/samba/libdsdb-module-private-samba.so"
  "opt:dc-libs:%{_libdir}/samba/libdsdb-garbage-collect-tombstones-private-samba.so"
  "opt:dc-libs:%{_libdir}/samba/libscavenge-dns-records-private-samba.so"
  "opt:dc-bind-dlz:%{_libdir}/samba/bind9/dlz_bind9_10.so"
  "opt:dc-bind-dlz:%{_libdir}/samba/bind9/dlz_bind9_11.so"
  "opt:dc-bind-dlz:%{_libdir}/samba/bind9/dlz_bind9_12.so"
  "opt:dc-bind-dlz:%{_libdir}/samba/bind9/dlz_bind9_14.so"
  "opt:dc-bind-dlz:%{_libdir}/samba/bind9/dlz_bind9_16.so"
  "opt:dc-bind-dlz:%{_libdir}/samba/bind9/dlz_bind9_18.so"
  "opt:devel:%{_includedir}/samba-4.0/charset.h"
  "opt:devel:%{_includedir}/samba-4.0/core/doserr.h"
  "opt:devel:%{_includedir}/samba-4.0/core/error.h"
  "opt:devel:%{_includedir}/samba-4.0/core/hresult.h"
  "opt:devel:%{_includedir}/samba-4.0/core/ntstatus.h"
  "opt:devel:%{_includedir}/samba-4.0/core/ntstatus_gen.h"
  "opt:devel:%{_includedir}/samba-4.0/core/werror.h"
  "opt:devel:%{_includedir}/samba-4.0/core/werror_gen.h"
  "opt:devel:%{_includedir}/samba-4.0/credentials.h"
  "opt:devel:%{_includedir}/samba-4.0/dcerpc.h"
  "opt:devel:%{_includedir}/samba-4.0/dcesrv_core.h"
  "opt:devel:%{_includedir}/samba-4.0/domain_credentials.h"
  "opt:devel:%{_includedir}/samba-4.0/gen_ndr/atsvc.h"
  "opt:devel:%{_includedir}/samba-4.0/gen_ndr/auth.h"
  "opt:devel:%{_includedir}/samba-4.0/gen_ndr/claims.h"
  "opt:devel:%{_includedir}/samba-4.0/gen_ndr/dcerpc.h"
  "opt:devel:%{_includedir}/samba-4.0/gen_ndr/krb5pac.h"
  "opt:devel:%{_includedir}/samba-4.0/gen_ndr/lsa.h"
  "opt:devel:%{_includedir}/samba-4.0/gen_ndr/misc.h"
  "opt:devel:%{_includedir}/samba-4.0/gen_ndr/nbt.h"
  "opt:devel:%{_includedir}/samba-4.0/gen_ndr/drsblobs.h"
  "opt:devel:%{_includedir}/samba-4.0/gen_ndr/drsuapi.h"
  "opt:devel:%{_includedir}/samba-4.0/gen_ndr/ndr_drsblobs.h"
  "opt:devel:%{_includedir}/samba-4.0/gen_ndr/ndr_drsuapi.h"
  "opt:devel:%{_includedir}/samba-4.0/gen_ndr/ndr_atsvc.h"
  "opt:devel:%{_includedir}/samba-4.0/gen_ndr/ndr_dcerpc.h"
  "opt:devel:%{_includedir}/samba-4.0/gen_ndr/ndr_krb5pac.h"
  "opt:devel:%{_includedir}/samba-4.0/gen_ndr/ndr_misc.h"
  "opt:devel:%{_includedir}/samba-4.0/gen_ndr/ndr_nbt.h"
  "opt:devel:%{_includedir}/samba-4.0/gen_ndr/ndr_samr.h"
  "opt:devel:%{_includedir}/samba-4.0/gen_ndr/ndr_samr_c.h"
  "opt:devel:%{_includedir}/samba-4.0/gen_ndr/ndr_svcctl.h"
  "opt:devel:%{_includedir}/samba-4.0/gen_ndr/ndr_svcctl_c.h"
  "opt:devel:%{_includedir}/samba-4.0/gen_ndr/netlogon.h"
  "opt:devel:%{_includedir}/samba-4.0/gen_ndr/samr.h"
  "opt:devel:%{_includedir}/samba-4.0/gen_ndr/security.h"
  "opt:devel:%{_includedir}/samba-4.0/gen_ndr/server_id.h"
  "opt:devel:%{_includedir}/samba-4.0/gen_ndr/svcctl.h"
  "opt:devel:%{_includedir}/samba-4.0/ldb_wrap.h"
  "opt:devel:%{_includedir}/samba-4.0/lookup_sid.h"
  "opt:devel:%{_includedir}/samba-4.0/machine_sid.h"
  "opt:devel:%{_includedir}/samba-4.0/ndr.h"
  "opt:devel:%{_includedir}/samba-4.0/ndr/ndr_dcerpc.h"
  "opt:devel:%{_includedir}/samba-4.0/ndr/ndr_drsblobs.h"
  "opt:devel:%{_includedir}/samba-4.0/ndr/ndr_drsuapi.h"
  "opt:devel:%{_includedir}/samba-4.0/ndr/ndr_krb5pac.h"
  "opt:devel:%{_includedir}/samba-4.0/ndr/ndr_svcctl.h"
  "opt:devel:%{_includedir}/samba-4.0/ndr/ndr_nbt.h"
  "opt:devel:%{_includedir}/samba-4.0/param.h"
  "opt:devel:%{_includedir}/samba-4.0/passdb.h"
  "opt:devel:%{_includedir}/samba-4.0/policy.h"
  "opt:devel:%{_includedir}/samba-4.0/rpc_common.h"
  "opt:devel:%{_includedir}/samba-4.0/samba/session.h"
  "opt:devel:%{_includedir}/samba-4.0/samba/version.h"
  "opt:devel:%{_includedir}/samba-4.0/share.h"
  "opt:devel:%{_includedir}/samba-4.0/smb2_lease_struct.h"
  "opt:devel:%{_includedir}/samba-4.0/smb3posix.h"
  "opt:devel:%{_includedir}/samba-4.0/smbconf.h"
  "opt:devel:%{_includedir}/samba-4.0/smb_ldap.h"
  "opt:devel:%{_includedir}/samba-4.0/smbldap.h"
  "opt:devel:%{_includedir}/samba-4.0/tdr.h"
  "opt:devel:%{_includedir}/samba-4.0/tsocket.h"
  "opt:devel:%{_includedir}/samba-4.0/tsocket_internal.h"
  "opt:devel:%{_includedir}/samba-4.0/util/attr.h"
  "opt:devel:%{_includedir}/samba-4.0/util/blocking.h"
  "opt:devel:%{_includedir}/samba-4.0/util/data_blob.h"
  "opt:devel:%{_includedir}/samba-4.0/util/debug.h"
  "opt:devel:%{_includedir}/samba-4.0/util/discard.h"
  "opt:devel:%{_includedir}/samba-4.0/util/fault.h"
  "opt:devel:%{_includedir}/samba-4.0/util/genrand.h"
  "opt:devel:%{_includedir}/samba-4.0/util/idtree.h"
  "opt:devel:%{_includedir}/samba-4.0/util/idtree_random.h"
  "opt:devel:%{_includedir}/samba-4.0/util/signal.h"
  "opt:devel:%{_includedir}/samba-4.0/util/substitute.h"
  "opt:devel:%{_includedir}/samba-4.0/util/talloc_keep_secret.h"
  "opt:devel:%{_includedir}/samba-4.0/util/tevent_ntstatus.h"
  "opt:devel:%{_includedir}/samba-4.0/util/tevent_unix.h"
  "opt:devel:%{_includedir}/samba-4.0/util/tevent_werror.h"
  "opt:devel:%{_includedir}/samba-4.0/util/time.h"
  "opt:devel:%{_includedir}/samba-4.0/util/tfork.h"
  "opt:devel:%{_includedir}/samba-4.0/util_ldb.h"
  "opt:devel:%{_libdir}/libdcerpc-binding.so"
  "opt:devel:%{_libdir}/libdcerpc-samr.so"
  "opt:devel:%{_libdir}/libdcerpc-server-core.so"
  "opt:devel:%{_libdir}/libdcerpc.so"
  "opt:devel:%{_libdir}/libndr-krb5pac.so"
  "opt:devel:%{_libdir}/libndr-nbt.so"
  "opt:devel:%{_libdir}/libndr-standard.so"
  "opt:devel:%{_libdir}/libndr.so"
  "opt:devel:%{_libdir}/libsamba-credentials.so"
  "opt:devel:%{_libdir}/libsamba-errors.so"
  "opt:devel:%{_libdir}/libsamba-hostconfig.so"
  "opt:devel:%{_libdir}/libsamba-util.so"
  "opt:devel:%{_libdir}/libsamdb.so"
  "opt:devel:%{_libdir}/libsmbconf.so"
  "opt:devel:%{_libdir}/libtevent-util.so"
  "opt:devel:%{_libdir}/pkgconfig/dcerpc.pc"
  "opt:devel:%{_libdir}/pkgconfig/dcerpc_samr.pc"
  "opt:devel:%{_libdir}/pkgconfig/ndr.pc"
  "opt:devel:%{_libdir}/pkgconfig/ndr_krb5pac.pc"
  "opt:devel:%{_libdir}/pkgconfig/ndr_nbt.pc"
  "opt:devel:%{_libdir}/pkgconfig/ndr_standard.pc"
  "opt:devel:%{_libdir}/pkgconfig/samba-credentials.pc"
  "opt:devel:%{_libdir}/pkgconfig/samba-hostconfig.pc"
  "opt:devel:%{_libdir}/pkgconfig/samba-policy.pc"
  "opt:devel:%{_libdir}/pkgconfig/samba-util.pc"
  "opt:devel:%{_libdir}/pkgconfig/samdb.pc"
  "opt:devel:%{_libdir}/libsamba-passdb.so"
  "opt:devel:%{_libdir}/libsamba-policy.so"
  "opt:devel:%{_libdir}/libsmbldap.so"
  "opt:devel:%{_includedir}/samba-4.0/dcerpc_server.h"
  "opt:devel:%{_libdir}/libdcerpc-server.so"
  "opt:devel:%{_libdir}/pkgconfig/dcerpc_server.pc"
  "opt:devel:%{_includedir}/samba-4.0/libsmbclient.h"
  "opt:devel:%{_includedir}/samba-4.0/wbclient.h"
  "opt:vfs-iouring:%{_libdir}/samba/vfs/io_uring.so"
  "opt:vfs-iouring:%{_mandir}/man8/vfs_io_uring.8*"
  "opt:vfs-glusterfs:%{_libdir}/samba/vfs/glusterfs.so"
  "opt:vfs-glusterfs:%{_mandir}/man8/vfs_glusterfs.8*"
  "opt:gpupdate:%{_mandir}/man8/samba-gpupdate.8*"
  "opt:gpupdate:%{_sbindir}/samba-gpupdate"
  "opt:krb5-printing:%{_libexecdir}/samba/smbspool_krb5_wrapper"
  "opt:krb5-printing:%{_mandir}/man8/smbspool_krb5_wrapper.8*"
  "opt:ldb-ldap-modules:%{_libdir}/samba/ldb/ldbsamba_extensions.so"
  "opt:ldb-ldap-modules:%{_libdir}/samba/ldb/ildap.so"
  "opt:ldb-ldap-modules:%{_libdir}/samba/ldb/ldap.so"
  "opt:libs:%{_libdir}/libdcerpc-samr.so.*"
  "opt:libs:%{_libdir}/samba/libLIBWBCLIENT-OLD-private-samba.so"
  "opt:libs:%{_libdir}/samba/libauth-unix-token-private-samba.so"
  "opt:libs:%{_libdir}/samba/libdcerpc-samba4-private-samba.so"
  "opt:libs:%{_libdir}/samba/libdnsserver-common-private-samba.so"
  "opt:libs:%{_libdir}/samba/libshares-private-samba.so"
  "opt:libs:%{_libdir}/samba/libsmbpasswdparser-private-samba.so"
  "opt:libs:%{_libdir}/samba/libxattr-tdb-private-samba.so"
  "opt:libs:%{_libdir}/samba/libREG-FULL-private-samba.so"
  "opt:libs:%{_libdir}/samba/libRPC-SERVER-LOOP-private-samba.so"
  "opt:libs:%{_libdir}/samba/libRPC-WORKER-private-samba.so"
  "opt:libs:%{_libdir}/samba/libauth-private-samba.so"
  "opt:libs:%{_libdir}/samba/libctdb-event-client-private-samba.so"
  "opt:libs:%{_libdir}/samba/libgpext-private-samba.so"
  "opt:libs:%{_libdir}/samba/libgpo-private-samba.so"
  "opt:libs:%{_libdir}/samba/libMESSAGING-private-samba.so"
  "opt:libs:%{_libdir}/samba/libnet-keytab-private-samba.so"
  "opt:libs:%{_libdir}/samba/libposix-eadb-private-samba.so"
  "opt:libs:%{_libdir}/samba/libprinter-driver-private-samba.so"
  "opt:libs:%{_libdir}/samba/libprinting-migrate-private-samba.so"
  "opt:libs:%{_libdir}/samba/libsmbd-base-private-samba.so"
  "opt:libs:%{_libdir}/samba/libsmbldaphelper-private-samba.so"
  "opt:libs:%{_libdir}/samba/libtorture-private-samba.so"
  "opt:libs:%{_libdir}/samba/libutil-crypt-private-samba.so"
  "opt:libs:%{_libdir}/samba/pdb/ldapsam.so"
  "opt:libnetapi:%{_libdir}/libnetapi.so.%{libnetapi_so_version}*"
  "opt:libnetapi-devel:%{_includedir}/samba-4.0/netapi.h"
  "opt:libnetapi-devel:%{_libdir}/libnetapi.so"
  "opt:libnetapi-devel:%{_libdir}/pkgconfig/netapi.pc"
  "opt:libsmbclient:%{_libdir}/libsmbclient.so.*"
  "opt:libsmbclient-devel:%{_includedir}/samba-4.0/libsmbclient.h"
  "opt:libsmbclient-devel:%{_libdir}/libsmbclient.so"
  "opt:libsmbclient-devel:%{_libdir}/pkgconfig/smbclient.pc"
  "opt:libsmbclient-devel:%{_mandir}/man7/libsmbclient.7*"
  "opt:libwbclient:%{_libdir}/libwbclient.so.%{libwbclient_so_version}*"
  "opt:libwbclient-devel:%{_includedir}/samba-4.0/wbclient.h"
  "opt:libwbclient-devel:%{_libdir}/libwbclient.so"
  "opt:libwbclient-devel:%{_libdir}/pkgconfig/wbclient.pc"
  "opt:pidl:%{_bindir}/pidl"
  "opt:pidl:%{perl_vendorlib}/Parse/Pidl.pm"
  "opt:pidl:%{perl_vendorlib}/Parse/Pidl/Base.pm"
  "opt:pidl:%{perl_vendorlib}/Parse/Pidl/CUtil.pm"
  "opt:pidl:%{perl_vendorlib}/Parse/Pidl/Samba4.pm"
  "opt:pidl:%{perl_vendorlib}/Parse/Pidl/Expr.pm"
  "opt:pidl:%{perl_vendorlib}/Parse/Pidl/ODL.pm"
  "opt:pidl:%{perl_vendorlib}/Parse/Pidl/Typelist.pm"
  "opt:pidl:%{perl_vendorlib}/Parse/Pidl/IDL.pm"
  "opt:pidl:%{perl_vendorlib}/Parse/Pidl/Compat.pm"
  "opt:pidl:%{perl_vendorlib}/Parse/Pidl/Wireshark/Conformance.pm"
  "opt:pidl:%{perl_vendorlib}/Parse/Pidl/Wireshark/NDR.pm"
  "opt:pidl:%{perl_vendorlib}/Parse/Pidl/Dump.pm"
  "opt:pidl:%{perl_vendorlib}/Parse/Pidl/Samba3/ServerNDR.pm"
  "opt:pidl:%{perl_vendorlib}/Parse/Pidl/Samba3/ClientNDR.pm"
  "opt:pidl:%{perl_vendorlib}/Parse/Pidl/Samba3/Template.pm"
  "opt:pidl:%{perl_vendorlib}/Parse/Pidl/Samba4/Header.pm"
  "opt:pidl:%{perl_vendorlib}/Parse/Pidl/Samba4/COM/Header.pm"
  "opt:pidl:%{perl_vendorlib}/Parse/Pidl/Samba4/COM/Proxy.pm"
  "opt:pidl:%{perl_vendorlib}/Parse/Pidl/Samba4/COM/Stub.pm"
  "opt:pidl:%{perl_vendorlib}/Parse/Pidl/Samba4/Python.pm"
  "opt:pidl:%{perl_vendorlib}/Parse/Pidl/Samba4/Template.pm"
  "opt:pidl:%{perl_vendorlib}/Parse/Pidl/Samba4/NDR/Server.pm"
  "opt:pidl:%{perl_vendorlib}/Parse/Pidl/Samba4/NDR/ServerCompat.pm"
  "opt:pidl:%{perl_vendorlib}/Parse/Pidl/Samba4/NDR/Client.pm"
  "opt:pidl:%{perl_vendorlib}/Parse/Pidl/Samba4/NDR/Parser.pm"
  "opt:pidl:%{perl_vendorlib}/Parse/Pidl/Samba4/TDR.pm"
  "opt:pidl:%{perl_vendorlib}/Parse/Pidl/NDR.pm"
  "opt:pidl:%{perl_vendorlib}/Parse/Pidl/Util.pm"
  "opt:pidl:%{_mandir}/man1/pidl.1*"
  "opt:pidl:%{_mandir}/man3/Parse::Pidl::Dump.3pm*"
  "opt:pidl:%{_mandir}/man3/Parse::Pidl::NDR.3pm*"
  "opt:pidl:%{_mandir}/man3/Parse::Pidl::Util.3pm*"
  "opt:pidl:%{_mandir}/man3/Parse::Pidl::Wireshark::Conformance.3pm*"
  "opt:pidl:%{_mandir}/man3/Parse::Pidl::Wireshark::NDR.3pm*"
  "opt:python3-%{name}:%{python3_sitearch}/samba/__init__.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/__pycache__/__init__.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/__pycache__/asn1.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/__pycache__/auth_util.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/__pycache__/colour.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/__pycache__/common.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/__pycache__/dbchecker.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/__pycache__/descriptor.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/__pycache__/dnsresolver.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/__pycache__/drs_utils.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/__pycache__/functional_level.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/__pycache__/generate_csr.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/__pycache__/getopt.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/__pycache__/gkdi.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/__pycache__/graph.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/__pycache__/hostconfig.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/__pycache__/idmap.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/__pycache__/join.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/__pycache__/key_credential_link.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/__pycache__/lsa_utils.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/__pycache__/logger.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/__pycache__/mdb_util.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/__pycache__/ms_display_specifiers.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/__pycache__/ms_schema.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/__pycache__/ndr.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/__pycache__/ntacls.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/__pycache__/nt_time.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/__pycache__/policies.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/__pycache__/safe_tarfile.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/__pycache__/sd_utils.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/__pycache__/sites.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/__pycache__/subnets.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/__pycache__/tdb_util.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/__pycache__/upgrade.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/__pycache__/upgradehelpers.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/__pycache__/xattr.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/_glue.*.so"
  "opt:python3-%{name}:%{python3_sitearch}/samba/_ldb.*.so"
  "opt:python3-%{name}:%{python3_sitearch}/samba/asn1.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/auth.*.so"
  "opt:python3-%{name}:%{python3_sitearch}/samba/auth_util.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/dbchecker.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/colour.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/common.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/compression.*.so"
  "opt:python3-%{name}:%{python3_sitearch}/samba/credentials.*.so"
  "opt:python3-%{name}:%{python3_sitearch}/samba/crypto.*.so"
  "opt:python3-%{name}:%{python3_sitearch}/samba/dcerpc/__pycache__/__init__.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/dcerpc/__init__.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/dcerpc/atsvc.*.so"
  "opt:python3-%{name}:%{python3_sitearch}/samba/dcerpc/auth.*.so"
  "opt:python3-%{name}:%{python3_sitearch}/samba/dcerpc/base.*.so"
  "opt:python3-%{name}:%{python3_sitearch}/samba/dcerpc/bcrypt_rsakey_blob.*.so"
  "opt:python3-%{name}:%{python3_sitearch}/samba/dcerpc/claims.*.so"
  "opt:python3-%{name}:%{python3_sitearch}/samba/dcerpc/conditional_ace.*.so"
  "opt:python3-%{name}:%{python3_sitearch}/samba/dcerpc/dcerpc.*.so"
  "opt:python3-%{name}:%{python3_sitearch}/samba/dcerpc/dfs.*.so"
  "opt:python3-%{name}:%{python3_sitearch}/samba/dcerpc/dns.*.so"
  "opt:python3-%{name}:%{python3_sitearch}/samba/dcerpc/dnsp.*.so"
  "opt:python3-%{name}:%{python3_sitearch}/samba/dcerpc/drsblobs.*.so"
  "opt:python3-%{name}:%{python3_sitearch}/samba/dcerpc/drsuapi.*.so"
  "opt:python3-%{name}:%{python3_sitearch}/samba/dcerpc/echo.*.so"
  "opt:python3-%{name}:%{python3_sitearch}/samba/dcerpc/epmapper.*.so"
  "opt:python3-%{name}:%{python3_sitearch}/samba/dcerpc/file_id.*.so"
  "opt:python3-%{name}:%{python3_sitearch}/samba/dcerpc/gkdi.*.so"
  "opt:python3-%{name}:%{python3_sitearch}/samba/dcerpc/gmsa.*.so"
  "opt:python3-%{name}:%{python3_sitearch}/samba/dcerpc/idmap.*.so"
  "opt:python3-%{name}:%{python3_sitearch}/samba/dcerpc/initshutdown.*.so"
  "opt:python3-%{name}:%{python3_sitearch}/samba/dcerpc/ioctl.*.so"
  "opt:python3-%{name}:%{python3_sitearch}/samba/dcerpc/irpc.*.so"
  "opt:python3-%{name}:%{python3_sitearch}/samba/dcerpc/keycredlink.*.so"
  "opt:python3-%{name}:%{python3_sitearch}/samba/dcerpc/krb5ccache.*.so"
  "opt:python3-%{name}:%{python3_sitearch}/samba/dcerpc/krb5pac.*.so"
  "opt:python3-%{name}:%{python3_sitearch}/samba/dcerpc/lsa.*.so"
  "opt:python3-%{name}:%{python3_sitearch}/samba/dcerpc/messaging.*.so"
  "opt:python3-%{name}:%{python3_sitearch}/samba/dcerpc/mdssvc.*.so"
  "opt:python3-%{name}:%{python3_sitearch}/samba/dcerpc/mgmt.*.so"
  "opt:python3-%{name}:%{python3_sitearch}/samba/dcerpc/misc.*.so"
  "opt:python3-%{name}:%{python3_sitearch}/samba/dcerpc/nbt.*.so"
  "opt:python3-%{name}:%{python3_sitearch}/samba/dcerpc/netlogon.*.so"
  "opt:python3-%{name}:%{python3_sitearch}/samba/dcerpc/ntlmssp.*.so"
  "opt:python3-%{name}:%{python3_sitearch}/samba/dcerpc/preg.*.so"
  "opt:python3-%{name}:%{python3_sitearch}/samba/dcerpc/samr.*.so"
  "opt:python3-%{name}:%{python3_sitearch}/samba/dcerpc/schannel.*.so"
  "opt:python3-%{name}:%{python3_sitearch}/samba/dcerpc/security.*.so"
  "opt:python3-%{name}:%{python3_sitearch}/samba/dcerpc/server_id.*.so"
  "opt:python3-%{name}:%{python3_sitearch}/samba/dcerpc/smb_acl.*.so"
  "opt:python3-%{name}:%{python3_sitearch}/samba/dcerpc/smb3posix.*.so"
  "opt:python3-%{name}:%{python3_sitearch}/samba/dcerpc/smbXsrv.*.so"
  "opt:python3-%{name}:%{python3_sitearch}/samba/dcerpc/spoolss.*.so"
  "opt:python3-%{name}:%{python3_sitearch}/samba/dcerpc/srvsvc.*.so"
  "opt:python3-%{name}:%{python3_sitearch}/samba/dcerpc/svcctl.*.so"
  "opt:python3-%{name}:%{python3_sitearch}/samba/dcerpc/tpm20_rsakey_blob.*.so"
  "opt:python3-%{name}:%{python3_sitearch}/samba/dcerpc/unixinfo.*.so"
  "opt:python3-%{name}:%{python3_sitearch}/samba/dcerpc/winbind.*.so"
  "opt:python3-%{name}:%{python3_sitearch}/samba/dcerpc/windows_event_ids.*.so"
  "opt:python3-%{name}:%{python3_sitearch}/samba/dcerpc/winreg.*.so"
  "opt:python3-%{name}:%{python3_sitearch}/samba/dcerpc/winspool.*.so"
  "opt:python3-%{name}:%{python3_sitearch}/samba/dcerpc/witness.*.so"
  "opt:python3-%{name}:%{python3_sitearch}/samba/dcerpc/wkssvc.*.so"
  "opt:python3-%{name}:%{python3_sitearch}/samba/dcerpc/xattr.*.so"
  "opt:python3-%{name}:%{python3_sitearch}/samba/descriptor.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/dnsresolver.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/domain/__init__.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/domain/__pycache__/__init__.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/domain/models/__init__.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/domain/models/__pycache__/__init__.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/domain/models/__pycache__/auth_policy.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/domain/models/__pycache__/auth_silo.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/domain/models/__pycache__/claim_type.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/domain/models/__pycache__/computer.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/domain/models/__pycache__/constants.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/domain/models/__pycache__/container.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/domain/models/__pycache__/exceptions.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/domain/models/__pycache__/fields.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/domain/models/__pycache__/gmsa.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/domain/models/__pycache__/group.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/domain/models/__pycache__/model.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/domain/models/__pycache__/org.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/domain/models/__pycache__/person.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/domain/models/__pycache__/query.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/domain/models/__pycache__/registry.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/domain/models/__pycache__/schema.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/domain/models/__pycache__/site.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/domain/models/__pycache__/subnet.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/domain/models/__pycache__/types.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/domain/models/__pycache__/user.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/domain/models/__pycache__/value_type.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/domain/models/auth_policy.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/domain/models/auth_silo.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/domain/models/claim_type.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/domain/models/computer.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/domain/models/constants.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/domain/models/container.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/domain/models/exceptions.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/domain/models/fields.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/domain/models/gmsa.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/domain/models/group.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/domain/models/model.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/domain/models/org.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/domain/models/person.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/domain/models/query.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/domain/models/registry.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/domain/models/schema.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/domain/models/site.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/domain/models/subnet.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/domain/models/types.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/domain/models/user.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/domain/models/value_type.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/drs_utils.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/dsdb.*.so"
  "opt:python3-%{name}:%{python3_sitearch}/samba/dsdb_dns.*.so"
  "opt:python3-%{name}:%{python3_sitearch}/samba/functional_level.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/gensec.*.so"
  "opt:python3-%{name}:%{python3_sitearch}/samba/getopt.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/gkdi.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/graph.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/hostconfig.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/idmap.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/join.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/lsa_utils.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/messaging.*.so"
  "opt:python3-%{name}:%{python3_sitearch}/samba/ndr.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/net.*.so"
  "opt:python3-%{name}:%{python3_sitearch}/samba/net_s3.*.so"
  "opt:python3-%{name}:%{python3_sitearch}/samba/ntstatus.*.so"
  "opt:python3-%{name}:%{python3_sitearch}/samba/posix_eadb.*.so"
  "opt:python3-%{name}:%{python3_sitearch}/samba/emulate/__pycache__/__init__.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/emulate/__pycache__/traffic.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/emulate/__pycache__/traffic_packets.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/emulate/__init__.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/emulate/traffic.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/emulate/traffic_packets.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/generate_csr.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/gp/__init__.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/gp/__pycache__/__init__.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/gp/__pycache__/gpclass.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/gp/__pycache__/gp_centrify_crontab_ext.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/gp/__pycache__/gp_centrify_sudoers_ext.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/gp/__pycache__/gp_cert_auto_enroll_ext.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/gp/__pycache__/gp_drive_maps_ext.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/gp/__pycache__/gp_chromium_ext.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/gp/__pycache__/gp_ext_loader.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/gp/__pycache__/gp_firefox_ext.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/gp/__pycache__/gp_firewalld_ext.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/gp/__pycache__/gp_gnome_settings_ext.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/gp/__pycache__/gp_msgs_ext.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/gp/__pycache__/gp_scripts_ext.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/gp/__pycache__/gp_sec_ext.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/gp/__pycache__/gp_smb_conf_ext.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/gp/__pycache__/gp_sudoers_ext.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/gp/__pycache__/vgp_access_ext.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/gp/__pycache__/vgp_files_ext.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/gp/__pycache__/vgp_issue_ext.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/gp/__pycache__/vgp_motd_ext.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/gp/__pycache__/vgp_openssh_ext.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/gp/__pycache__/vgp_startup_scripts_ext.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/gp/__pycache__/vgp_sudoers_ext.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/gp/__pycache__/vgp_symlink_ext.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/gp/gpclass.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/gp/gp_gnome_settings_ext.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/gp/gp_scripts_ext.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/gp/gp_sec_ext.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/gp/gp_centrify_crontab_ext.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/gp/gp_centrify_sudoers_ext.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/gp/gp_cert_auto_enroll_ext.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/gp/gp_drive_maps_ext.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/gp/gp_chromium_ext.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/gp/gp_ext_loader.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/gp/gp_firefox_ext.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/gp/gp_firewalld_ext.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/gp/gp_msgs_ext.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/gp/gp_smb_conf_ext.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/gp/gp_sudoers_ext.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/gp/util/__pycache__/logging.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/gp/util/logging.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/gp/vgp_access_ext.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/gp/vgp_files_ext.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/gp/vgp_issue_ext.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/gp/vgp_motd_ext.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/gp/vgp_openssh_ext.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/gp/vgp_startup_scripts_ext.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/gp/vgp_sudoers_ext.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/gp/vgp_symlink_ext.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/gpo.*.so"
  "opt:python3-%{name}:%{python3_sitearch}/samba/gp_parse/__init__.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/gp_parse/__pycache__/__init__.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/gp_parse/__pycache__/gp_aas.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/gp_parse/__pycache__/gp_csv.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/gp_parse/__pycache__/gp_inf.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/gp_parse/__pycache__/gp_ini.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/gp_parse/__pycache__/gp_pol.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/gp_parse/gp_aas.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/gp_parse/gp_csv.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/gp_parse/gp_inf.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/gp_parse/gp_ini.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/gp_parse/gp_pol.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/hresult.*.so"
  "opt:python3-%{name}:%{python3_sitearch}/samba/key_credential_link.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/logger.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/mdb_util.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/ms_display_specifiers.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/ms_schema.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netbios.*.so"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/__init__.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/__pycache__/__init__.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/__pycache__/common.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/__pycache__/computer.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/__pycache__/computer_generate_csr.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/__pycache__/computer_keytrust.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/__pycache__/contact.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/__pycache__/dbcheck.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/__pycache__/delegation.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/__pycache__/dns.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/__pycache__/drs.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/__pycache__/dsacl.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/__pycache__/encoders.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/__pycache__/forest.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/__pycache__/fsmo.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/__pycache__/gpcommon.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/__pycache__/gpo.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/__pycache__/group.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/__pycache__/ldapcmp.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/__pycache__/main.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/__pycache__/nettime.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/__pycache__/ntacl.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/__pycache__/ou.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/__pycache__/processes.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/__pycache__/pso.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/__pycache__/rodc.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/__pycache__/shell.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/__pycache__/schema.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/__pycache__/sites.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/__pycache__/spn.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/__pycache__/testparm.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/__pycache__/validators.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/__pycache__/visualize.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/common.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/computer.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/computer_generate_csr.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/computer_keytrust.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/contact.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/dbcheck.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/delegation.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/domain/__init__.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/domain/__pycache__/__init__.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/domain/__pycache__/backup.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/domain/__pycache__/classicupgrade.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/domain/__pycache__/common.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/domain/__pycache__/dcpromo.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/domain/__pycache__/demote.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/domain/__pycache__/functional_prep.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/domain/__pycache__/info.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/domain/__pycache__/join.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/domain/__pycache__/keytab.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/domain/__pycache__/leave.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/domain/__pycache__/level.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/domain/__pycache__/passwordsettings.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/domain/__pycache__/provision.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/domain/__pycache__/samba3upgrade.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/domain/__pycache__/schemaupgrade.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/domain/__pycache__/tombstones.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/domain/__pycache__/trust.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/domain/auth/__init__.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/domain/auth/__pycache__/__init__.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/domain/auth/policy/__init__.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/domain/auth/policy/__pycache__/__init__.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/domain/auth/policy/__pycache__/computer_allowed_to_authenticate_to.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/domain/auth/policy/__pycache__/policy.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/domain/auth/policy/__pycache__/service_allowed_to_authenticate_from.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/domain/auth/policy/__pycache__/service_allowed_to_authenticate_to.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/domain/auth/policy/__pycache__/user_allowed_to_authenticate_from.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/domain/auth/policy/__pycache__/user_allowed_to_authenticate_to.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/domain/auth/policy/computer_allowed_to_authenticate_to.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/domain/auth/policy/policy.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/domain/auth/policy/service_allowed_to_authenticate_from.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/domain/auth/policy/service_allowed_to_authenticate_to.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/domain/auth/policy/user_allowed_to_authenticate_from.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/domain/auth/policy/user_allowed_to_authenticate_to.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/domain/auth/silo/__init__.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/domain/auth/silo/__pycache__/__init__.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/domain/auth/silo/__pycache__/member.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/domain/auth/silo/__pycache__/silo.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/domain/auth/silo/member.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/domain/auth/silo/silo.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/domain/backup.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/domain/claim/__init__.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/domain/claim/__pycache__/__init__.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/domain/claim/__pycache__/claim_type.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/domain/claim/__pycache__/value_type.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/domain/claim/claim_type.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/domain/claim/value_type.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/domain/classicupgrade.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/domain/common.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/domain/dcpromo.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/domain/demote.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/domain/functional_prep.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/domain/info.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/domain/join.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/domain/kds/__init__.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/domain/kds/__pycache__/__init__.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/domain/kds/__pycache__/root_key.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/domain/kds/root_key.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/domain/keytab.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/domain/leave.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/domain/level.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/domain/passwordsettings.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/domain/provision.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/domain/samba3upgrade.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/domain/schemaupgrade.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/domain/tombstones.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/domain/trust.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/dns.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/drs.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/dsacl.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/encoders.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/forest.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/fsmo.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/gpcommon.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/gpo.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/group.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/ldapcmp.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/main.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/nettime.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/ntacl.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/ou.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/processes.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/pso.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/rodc.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/schema.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/service_account/__init__.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/service_account/__pycache__/__init__.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/service_account/__pycache__/group_msa_membership.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/service_account/__pycache__/service_account.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/service_account/group_msa_membership.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/service_account/service_account.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/shell.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/sites.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/spn.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/testparm.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/user/__init__.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/user/add.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/user/add_unix_attrs.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/user/auth/__init__.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/user/auth/policy.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/user/auth/__pycache__/__init__.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/user/auth/__pycache__/policy.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/user/auth/__pycache__/silo.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/user/auth/silo.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/user/delete.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/user/disable.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/user/edit.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/user/enable.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/user/generate_csr.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/user/getgroups.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/user/keytrust.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/user/list.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/user/move.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/user/password.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/user/__pycache__/__init__.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/user/__pycache__/add.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/user/__pycache__/add_unix_attrs.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/user/__pycache__/delete.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/user/__pycache__/disable.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/user/__pycache__/edit.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/user/__pycache__/enable.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/user/__pycache__/generate_csr.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/user/__pycache__/getgroups.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/user/__pycache__/keytrust.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/user/__pycache__/list.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/user/__pycache__/move.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/user/__pycache__/password.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/user/__pycache__/rename.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/user/__pycache__/sensitive.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/user/__pycache__/setexpiry.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/user/__pycache__/setpassword.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/user/__pycache__/setprimarygroup.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/user/__pycache__/unlock.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/user/readpasswords/common.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/user/readpasswords/get_kerberos_ticket.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/user/readpasswords/getpassword.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/user/readpasswords/__init__.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/user/readpasswords/__pycache__/__init__.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/user/readpasswords/__pycache__/common.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/user/readpasswords/__pycache__/get_kerberos_ticket.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/user/readpasswords/__pycache__/getpassword.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/user/readpasswords/__pycache__/show.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/user/readpasswords/__pycache__/syncpasswords.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/user/readpasswords/show.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/user/readpasswords/syncpasswords.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/user/rename.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/user/sensitive.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/user/setexpiry.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/user/setpassword.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/user/setprimarygroup.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/user/unlock.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/validators.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/netcmd/visualize.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/ntacls.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/nt_time.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/param.*.so"
  "opt:python3-%{name}:%{python3_sitearch}/samba/policies.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/policy.*.so"
  "opt:python3-%{name}:%{python3_sitearch}/samba/registry.*.so"
  "opt:python3-%{name}:%{python3_sitearch}/samba/reparse_symlink.*.so"
  "opt:python3-%{name}:%{python3_sitearch}/samba/security.*.so"
  "opt:python3-%{name}:%{python3_sitearch}/samba/safe_tarfile.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/samba3/__init__.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/samba3/__pycache__/__init__.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/samba3/__pycache__/libsmb_samba_internal.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/samba3/libsmb_samba_cwrapper.cpython*.so"
  "opt:python3-%{name}:%{python3_sitearch}/samba/samba3/libsmb_samba_internal.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/samba3/mdscli.*.so"
  "opt:python3-%{name}:%{python3_sitearch}/samba/samba3/param.*.so"
  "opt:python3-%{name}:%{python3_sitearch}/samba/samba3/passdb.*.so"
  "opt:python3-%{name}:%{python3_sitearch}/samba/samba3/smbconf.*.so"
  "opt:python3-%{name}:%{python3_sitearch}/samba/samba3/smbd.*.so"
  "opt:python3-%{name}:%{python3_sitearch}/samba/sd_utils.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/sites.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/smbconf.*.so"
  "opt:python3-%{name}:%{python3_sitearch}/samba/subnets.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/subunit/__init__.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/subunit/__pycache__/__init__.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/subunit/__pycache__/run.*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/samba/subunit/run.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/tdb_util.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/upgrade.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/upgradehelpers.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/werror.*.so"
  "opt:python3-%{name}:%{python3_sitearch}/samba/xattr.py"
  "opt:python3-%{name}:%{python3_sitearch}/samba/xattr_native.*.so"
  "opt:python3-%{name}:%{python3_sitearch}/samba/xattr_tdb.*.so"
  "opt:python3-%{name}:%{_libdir}/samba/libsamba-net-join.cpython*.so"
  "opt:python3-%{name}:%{_libdir}/samba/libsamba-python.cpython*.so"
  "opt:python3-%{name}:%{_libdir}/samba/libpyldb-util.cpython*.so"
  "opt:python3-%{name}:%{_libdir}/samba/libpytalloc-util.cpython*.so"
  "opt:python3-%{name}:%{python3_sitearch}/__pycache__/_ldb_text*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/__pycache__/_tdb_text*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/__pycache__/tevent*.pyc"
  "opt:python3-%{name}:%{python3_sitearch}/_ldb_text.py"
  "opt:python3-%{name}:%{python3_sitearch}/_tdb_text.py"
  "opt:python3-%{name}:%{python3_sitearch}/_tevent.cpython*.so"
  "opt:python3-%{name}:%{python3_sitearch}/ldb.cpython*.so"
  "opt:python3-%{name}:%{python3_sitearch}/talloc.cpython*.so"
  "opt:python3-%{name}:%{python3_sitearch}/tdb.cpython*.so"
  "opt:python3-%{name}:%{python3_sitearch}/tevent.py"
  "opt:python3-%{name}-dc:%{python3_sitearch}/samba/samdb.py"
  "opt:python3-%{name}-dc:%{python3_sitearch}/samba/schema.py"
  "opt:python3-%{name}-dc:%{python3_sitearch}/samba/__pycache__/domain_update.*.pyc"
  "opt:python3-%{name}-dc:%{python3_sitearch}/samba/__pycache__/dnsserver.*.pyc"
  "opt:python3-%{name}-dc:%{python3_sitearch}/samba/__pycache__/forest_update.*.pyc"
  "opt:python3-%{name}-dc:%{python3_sitearch}/samba/__pycache__/ms_forest_updates_markdown.*.pyc"
  "opt:python3-%{name}-dc:%{python3_sitearch}/samba/__pycache__/ms_schema_markdown.*.pyc"
  "opt:python3-%{name}-dc:%{python3_sitearch}/samba/__pycache__/remove_dc.*.pyc"
  "opt:python3-%{name}-dc:%{python3_sitearch}/samba/__pycache__/samdb.*.pyc"
  "opt:python3-%{name}-dc:%{python3_sitearch}/samba/__pycache__/schema.*.pyc"
  "opt:python3-%{name}-dc:%{python3_sitearch}/samba/__pycache__/uptodateness.*.pyc"
  "opt:python3-%{name}-dc:%{python3_sitearch}/samba/dcerpc/dnsserver.*.so"
  "opt:python3-%{name}-dc:%{python3_sitearch}/samba/dckeytab.*.so"
  "opt:python3-%{name}-dc:%{python3_sitearch}/samba/domain_update.py"
  "opt:python3-%{name}-dc:%{python3_sitearch}/samba/forest_update.py"
  "opt:python3-%{name}-dc:%{python3_sitearch}/samba/ms_forest_updates_markdown.py"
  "opt:python3-%{name}-dc:%{python3_sitearch}/samba/ms_schema_markdown.py"
  "opt:python3-%{name}-dc:%{python3_sitearch}/samba/kcc/__init__.py"
  "opt:python3-%{name}-dc:%{python3_sitearch}/samba/kcc/debug.py"
  "opt:python3-%{name}-dc:%{python3_sitearch}/samba/kcc/graph.py"
  "opt:python3-%{name}-dc:%{python3_sitearch}/samba/kcc/graph_utils.py"
  "opt:python3-%{name}-dc:%{python3_sitearch}/samba/kcc/kcc_utils.py"
  "opt:python3-%{name}-dc:%{python3_sitearch}/samba/kcc/ldif_import_export.py"
  "opt:python3-%{name}-dc:%{python3_sitearch}/samba/dnsserver.py"
  "opt:python3-%{name}-dc:%{python3_sitearch}/samba/kcc/__pycache__/__init__.*.pyc"
  "opt:python3-%{name}-dc:%{python3_sitearch}/samba/kcc/__pycache__/debug.*.pyc"
  "opt:python3-%{name}-dc:%{python3_sitearch}/samba/kcc/__pycache__/graph.*.pyc"
  "opt:python3-%{name}-dc:%{python3_sitearch}/samba/kcc/__pycache__/graph_utils.*.pyc"
  "opt:python3-%{name}-dc:%{python3_sitearch}/samba/kcc/__pycache__/kcc_utils.*.pyc"
  "opt:python3-%{name}-dc:%{python3_sitearch}/samba/kcc/__pycache__/ldif_import_export.*.pyc"
  "opt:python3-%{name}-dc:%{python3_sitearch}/samba/provision/backend.py"
  "opt:python3-%{name}-dc:%{python3_sitearch}/samba/provision/common.py"
  "opt:python3-%{name}-dc:%{python3_sitearch}/samba/provision/kerberos.py"
  "opt:python3-%{name}-dc:%{python3_sitearch}/samba/provision/kerberos_implementation.py"
  "opt:python3-%{name}-dc:%{python3_sitearch}/samba/provision/sambadns.py"
  "opt:python3-%{name}-dc:%{python3_sitearch}/samba/provision/__init__.py"
  "opt:python3-%{name}-dc:%{python3_sitearch}/samba/provision/__pycache__/__init__.*.pyc"
  "opt:python3-%{name}-dc:%{python3_sitearch}/samba/provision/__pycache__/backend.*.pyc"
  "opt:python3-%{name}-dc:%{python3_sitearch}/samba/provision/__pycache__/common.*.pyc"
  "opt:python3-%{name}-dc:%{python3_sitearch}/samba/provision/__pycache__/kerberos.*.pyc"
  "opt:python3-%{name}-dc:%{python3_sitearch}/samba/provision/__pycache__/kerberos_implementation.*.pyc"
  "opt:python3-%{name}-dc:%{python3_sitearch}/samba/provision/__pycache__/sambadns.*.pyc"
  "opt:python3-%{name}-dc:%{python3_sitearch}/samba/remove_dc.py"
  "opt:python3-%{name}-dc:%{python3_sitearch}/samba/uptodateness.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__init__.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/__init__.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/audit_log_base.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/audit_log_dsdb.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/audit_log_pass_change.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/auth.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/auth_log.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/auth_log_base.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/auth_log_pass_change.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/auth_log_ncalrpc.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/auth_log_netlogon.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/auth_log_netlogon_bad_creds.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/auth_log_samlogon.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/auth_log_winbind.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/bcrypt_rsakey_blob.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/common.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/complex_expressions.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/compression.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/conditional_ace_assembler.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/conditional_ace_bytes.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/conditional_ace_claims.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/core.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/credentials.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/cred_opt.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/dckeytab.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/dns.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/dns_aging.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/dns_base.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/dns_forwarder.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/dns_invalid.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/dns_packet.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/dns_tkey.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/dns_wildcard.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/dsdb.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/dsdb_api.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/dsdb_dn.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/dsdb_dns.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/dsdb_lock.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/dsdb_quiet_env_tests.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/dsdb_quiet_provision_tests.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/dsdb_schema_attributes.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/docs.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/domain_backup.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/domain_backup_offline.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/encrypted_secrets.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/gensec.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/get_opt.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/getdcname.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/gkdi.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/glue.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/gpo.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/gpo_member.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/graph.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/group_audit.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/hostconfig.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/imports.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/join.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/key_credential_link.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/key_credential_link_samdb.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/krb5_credentials.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/ldap_raw.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/ldap_referrals.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/ldap_spn.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/ldap_upn_sam_account.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/ldap_whoami.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/loadparm.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/logfiles.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/libsmb.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/libsmb-basic.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/lsa_string.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/messaging.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/netbios.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/netcmd.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/net_join_no_spnego.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/net_join.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/netlogonsvc.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/nps_echo_test.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/ntacl_resource_attr_ace.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/ntacls_backup.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/ntacls.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/ntlmdisabled.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/ntlm_auth.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/ntlm_auth_base.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/ntlm_auth_krb5.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/pam_winbind.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/pam_winbind_chauthtok.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/pam_winbind_setcred.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/pam_winbind_warn_pwd_expire.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/param.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/password_hash.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/password_hash_fl2003.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/password_hash_fl2008.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/password_hash_gpgme.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/password_hash_ldap.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/password_quality.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/password_test.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/policy.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/posixacl.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/prefork_restart.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/process_limits.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/provision.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/pso.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/py_credentials.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/registry.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/reparsepoints.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/rust.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/s3idmapdb.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/s3param.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/s3passdb.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/s3registry.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/s3windb.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/s3_net_join.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/safe_tarfile.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/samba_upgradedns_lmdb.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/samba_startup_fl_change.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/samba3sam.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/samdb.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/samdb_api.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/sddl.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/sddl_conditional_ace.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/security.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/security_descriptors.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/segfault.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/sid_strings.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/smb.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/smb1posix.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/smb2symlink.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/smb3unix.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/smbconf.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/smb-notify.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/smbd_base.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/smbd_fuzztest.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/source.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/source_chars.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/strings.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/subunitrun.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/tdb_util.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/token_factory.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/tpm20_rsakey_blob.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/upgrade.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/upgradeprovision.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/upgradeprovisionneeddc.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/usage.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/__pycache__/xattr.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/audit_log_base.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/audit_log_dsdb.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/audit_log_pass_change.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/auth.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/auth_log.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/auth_log_base.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/auth_log_ncalrpc.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/auth_log_netlogon_bad_creds.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/auth_log_netlogon.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/auth_log_pass_change.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/auth_log_samlogon.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/auth_log_winbind.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/bcrypt_rsakey_blob.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/blackbox/__init__.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/blackbox/__pycache__/__init__.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/blackbox/__pycache__/bug13653.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/blackbox/__pycache__/check_output.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/blackbox/__pycache__/claims.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/blackbox/__pycache__/downgradedatabase.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/blackbox/__pycache__/gmsa.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/blackbox/__pycache__/http_chunk.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/blackbox/__pycache__/http_content.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/blackbox/__pycache__/mdsearch.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/blackbox/__pycache__/misc_dfs_widelink.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/blackbox/__pycache__/ndrdump.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/blackbox/__pycache__/netads_dns.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/blackbox/__pycache__/netads_json.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/blackbox/__pycache__/rpcd_witness_samba_only.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/blackbox/__pycache__/samba_dnsupdate.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/blackbox/__pycache__/smbcacls.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/blackbox/__pycache__/smbcacls_basic.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/blackbox/__pycache__/smbcacls_dfs_propagate_inherit.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/blackbox/__pycache__/smbcacls_propagate_inhertance.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/blackbox/__pycache__/smbcacls_save_restore.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/blackbox/__pycache__/smbcontrol.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/blackbox/__pycache__/smbcontrol_process.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/blackbox/__pycache__/traffic_learner.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/blackbox/__pycache__/traffic_replay.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/blackbox/__pycache__/traffic_summary.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/blackbox/bug13653.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/blackbox/check_output.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/blackbox/claims.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/blackbox/downgradedatabase.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/blackbox/gmsa.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/blackbox/http_chunk.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/blackbox/http_content.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/blackbox/mdsearch.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/blackbox/misc_dfs_widelink.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/blackbox/ndrdump.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/blackbox/netads_dns.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/blackbox/netads_json.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/blackbox/rpcd_witness_samba_only.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/blackbox/samba_dnsupdate.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/blackbox/smbcacls.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/blackbox/smbcacls_basic.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/blackbox/smbcacls_dfs_propagate_inherit.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/blackbox/smbcacls_propagate_inhertance.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/blackbox/smbcacls_save_restore.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/blackbox/smbcontrol.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/blackbox/smbcontrol_process.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/blackbox/traffic_learner.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/blackbox/traffic_replay.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/blackbox/traffic_summary.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/common.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/compression.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/complex_expressions.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/conditional_ace_assembler.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/conditional_ace_bytes.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/conditional_ace_claims.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/core.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/credentials.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/cred_opt.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/dcerpc/__init__.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/dcerpc/__pycache__/__init__.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/dcerpc/__pycache__/array.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/dcerpc/__pycache__/bare.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/dcerpc/__pycache__/binding.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/dcerpc/__pycache__/dfs.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/dcerpc/__pycache__/dnsserver.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/dcerpc/__pycache__/integer.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/dcerpc/__pycache__/lsa.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/dcerpc/__pycache__/lsa_utils.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/dcerpc/__pycache__/mdssvc.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/dcerpc/__pycache__/misc.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/dcerpc/__pycache__/raw_protocol.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/dcerpc/__pycache__/raw_testcase.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/dcerpc/__pycache__/registry.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/dcerpc/__pycache__/rpc_talloc.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/dcerpc/__pycache__/rpcecho.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/dcerpc/__pycache__/sam.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/dcerpc/__pycache__/samr_change_password.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/dcerpc/__pycache__/srvsvc.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/dcerpc/__pycache__/string_tests.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/dcerpc/__pycache__/testrpc.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/dcerpc/__pycache__/unix.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/dcerpc/array.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/dcerpc/bare.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/dcerpc/binding.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/dcerpc/dfs.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/dcerpc/dnsserver.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/dcerpc/integer.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/dcerpc/lsa.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/dcerpc/lsa_utils.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/dcerpc/mdssvc.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/dcerpc/misc.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/dcerpc/raw_protocol.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/dcerpc/raw_testcase.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/dcerpc/registry.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/dcerpc/rpc_talloc.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/dcerpc/rpcecho.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/dcerpc/sam.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/dcerpc/samr_change_password.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/dcerpc/srvsvc.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/dcerpc/string_tests.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/dcerpc/testrpc.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/dcerpc/unix.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/dckeytab.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/dns.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/dns_aging.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/dns_base.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/dns_forwarder.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/dns_forwarder_helpers/__pycache__/server.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/dns_forwarder_helpers/server.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/dns_invalid.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/dns_packet.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/dns_tkey.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/dns_wildcard.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/dsdb.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/dsdb_api.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/dsdb_dn.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/dsdb_dns.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/dsdb_lock.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/dsdb_schema_attributes.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/dsdb_quiet_env_tests.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/dsdb_quiet_provision_tests.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/docs.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/domain_backup.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/domain_backup_offline.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/emulate/__init__.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/emulate/__pycache__/__init__.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/emulate/__pycache__/traffic.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/emulate/__pycache__/traffic_packet.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/emulate/traffic.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/emulate/traffic_packet.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/encrypted_secrets.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/gensec.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/getdcname.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/get_opt.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/gkdi.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/glue.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/gpo.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/gpo_member.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/graph.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/group_audit.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/hostconfig.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/imports.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/join.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/kcc/__init__.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/kcc/__pycache__/__init__.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/kcc/__pycache__/graph.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/kcc/__pycache__/graph_utils.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/kcc/__pycache__/kcc_utils.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/kcc/__pycache__/ldif_import_export.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/kcc/graph.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/kcc/graph_utils.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/kcc/kcc_utils.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/kcc/ldif_import_export.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/key_credential_link.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/key_credential_link_samdb.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/krb5/__pycache__/alias_tests.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/krb5/__pycache__/as_canonicalization_tests.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/krb5/__pycache__/as_req_tests.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/krb5/__pycache__/authn_policy_tests.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/krb5/__pycache__/claims_in_pac.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/krb5/__pycache__/claims_tests.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/krb5/__pycache__/compatability_tests.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/krb5/__pycache__/conditional_ace_tests.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/krb5/__pycache__/device_tests.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/krb5/__pycache__/etype_tests.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/krb5/__pycache__/fast_tests.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/krb5/__pycache__/gkdi_tests.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/krb5/__pycache__/gmsa_tests.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/krb5/__pycache__/group_tests.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/krb5/__pycache__/kcrypto.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/krb5/__pycache__/kdc_base_test.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/krb5/__pycache__/kdc_tests.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/krb5/__pycache__/kdc_tgs_tests.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/krb5/__pycache__/kdc_tgt_tests.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/krb5/__pycache__/key_trust_tests.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/krb5/__pycache__/kpasswd_tests.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/krb5/__pycache__/lockout_tests.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/krb5/__pycache__/ms_kile_client_principal_lookup_tests.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/krb5/__pycache__/netlogon.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/krb5/__pycache__/nt_hash_tests.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/krb5/__pycache__/pac_align_tests.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/krb5/__pycache__/pkinit_certificate_mapping_tests.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/krb5/__pycache__/pkinit_tests.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/krb5/__pycache__/protected_users_tests.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/krb5/__pycache__/raw_testcase.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/krb5/__pycache__/rfc4120_constants.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/krb5/__pycache__/rfc4120_pyasn1.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/krb5/__pycache__/rfc4120_pyasn1_generated.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/krb5/__pycache__/rodc_tests.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/krb5/__pycache__/simple_tests.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/krb5/__pycache__/s4u_tests.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/krb5/__pycache__/salt_tests.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/krb5/__pycache__/spn_tests.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/krb5/__pycache__/test_ccache.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/krb5/__pycache__/test_idmap_nss.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/krb5/__pycache__/test_ldap.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/krb5/__pycache__/test_min_domain_uid.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/krb5/__pycache__/test_rpc.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/krb5/__pycache__/test_smb.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/krb5/__pycache__/xrealm_tests.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/krb5/alias_tests.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/krb5/as_canonicalization_tests.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/krb5/as_req_tests.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/krb5/authn_policy_tests.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/krb5/claims_in_pac.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/krb5/claims_tests.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/krb5/compatability_tests.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/krb5/conditional_ace_tests.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/krb5/device_tests.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/krb5/etype_tests.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/krb5/fast_tests.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/krb5/gkdi_tests.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/krb5/gmsa_tests.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/krb5/group_tests.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/krb5/kcrypto.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/krb5/kdc_base_test.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/krb5/kdc_tests.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/krb5/kdc_tgs_tests.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/krb5/kdc_tgt_tests.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/krb5/key_trust_tests.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/krb5/kpasswd_tests.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/krb5/lockout_tests.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/krb5/ms_kile_client_principal_lookup_tests.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/krb5/netlogon.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/krb5/nt_hash_tests.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/krb5/pac_align_tests.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/krb5/pkinit_certificate_mapping_tests.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/krb5/pkinit_tests.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/krb5/protected_users_tests.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/krb5/raw_testcase.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/krb5/rfc4120_constants.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/krb5/rfc4120_pyasn1.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/krb5/rfc4120_pyasn1_generated.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/krb5/rodc_tests.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/krb5/simple_tests.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/krb5/test_idmap_nss.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/krb5/test_ccache.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/krb5/test_ldap.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/krb5/test_min_domain_uid.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/krb5/test_rpc.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/krb5/test_smb.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/krb5/s4u_tests.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/krb5/salt_tests.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/krb5/spn_tests.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/krb5/xrealm_tests.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/krb5_credentials.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/ldap_raw.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/ldap_spn.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/ldap_referrals.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/ldap_upn_sam_account.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/ldap_whoami.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/libsmb.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/libsmb-basic.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/loadparm.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/logfiles.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/lsa_string.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/messaging.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/ndr/gkdi.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/ndr/gmsa.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/ndr/sd.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/ndr/__pycache__/gkdi.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/ndr/__pycache__/gmsa.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/ndr/__pycache__/sd.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/ndr/__pycache__/wbint.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/ndr/wbint.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/netbios.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/netcmd.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/net_join_no_spnego.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/net_join.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/netlogonsvc.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/nps_echo_test.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/nss/__pycache__/base.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/nss/__pycache__/group.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/nss/base.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/nss/group.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/ntacl_resource_attr_ace.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/ntacls.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/ntacls_backup.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/ntlmdisabled.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/ntlm_auth.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/ntlm_auth_base.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/ntlm_auth_krb5.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/pam_winbind.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/pam_winbind_chauthtok.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/pam_winbind_setcred.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/pam_winbind_warn_pwd_expire.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/param.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/password_hash.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/password_hash_fl2003.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/password_hash_fl2008.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/password_hash_gpgme.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/password_hash_ldap.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/password_quality.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/password_test.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/policy.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/posixacl.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/prefork_restart.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/process_limits.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/provision.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/pso.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/py_credentials.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/registry.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/reparsepoints.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/rust.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/s3idmapdb.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/s3param.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/s3passdb.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/s3registry.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/s3windb.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/s3_net_join.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/safe_tarfile.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba3sam.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_startup_fl_change.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_upgradedns_lmdb.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/__init__.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/__pycache__/__init__.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/__pycache__/base.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/__pycache__/computer.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/__pycache__/contact.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/__pycache__/demote.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/__pycache__/dnscmd.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/__pycache__/domain_auth_policy.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/__pycache__/domain_auth_silo.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/__pycache__/domain_claim.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/__pycache__/domain_kds_root_key.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/__pycache__/domain_models.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/__pycache__/drs_clone_dc_data_lmdb_size.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/__pycache__/dsacl.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/__pycache__/forest.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/__pycache__/fsmo.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/__pycache__/gpo.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/__pycache__/gpo_exts.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/__pycache__/group.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/__pycache__/help.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/__pycache__/join.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/__pycache__/join_lmdb_size.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/__pycache__/join_member.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/__pycache__/ntacl.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/__pycache__/ou.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/__pycache__/passwordsettings.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/__pycache__/processes.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/__pycache__/promote_dc_lmdb_size.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/__pycache__/provision_lmdb_size.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/__pycache__/provision_password_check.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/__pycache__/provision_userPassword_crypt.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/__pycache__/rodc.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/__pycache__/schema.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/__pycache__/service_account.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/__pycache__/silo_base.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/__pycache__/sites.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/__pycache__/timecmd.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/__pycache__/user.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/__pycache__/user_auth_policy.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/__pycache__/user_auth_silo.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/__pycache__/user_check_password_script.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/__pycache__/user_generate_csr.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/__pycache__/user_get_kerberos_ticket.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/__pycache__/user_getpassword_gmsa.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/__pycache__/user_keytrust.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/__pycache__/user_virtualCryptSHA.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/__pycache__/user_virtualCryptSHA_base.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/__pycache__/user_virtualCryptSHA_gpg.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/__pycache__/user_virtualCryptSHA_userPassword.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/__pycache__/user_wdigest.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/__pycache__/visualize.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/__pycache__/visualize_drs.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/base.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/computer.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/contact.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/demote.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/dnscmd.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/domain_auth_policy.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/domain_auth_silo.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/domain_claim.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/domain_kds_root_key.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/domain_models.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/drs_clone_dc_data_lmdb_size.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/dsacl.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/forest.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/fsmo.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/gpo.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/gpo_exts.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/group.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/help.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/join.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/join_lmdb_size.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/join_member.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/ntacl.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/ou.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/passwordsettings.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/processes.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/promote_dc_lmdb_size.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/provision_lmdb_size.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/provision_password_check.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/provision_userPassword_crypt.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/rodc.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/schema.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/service_account.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/silo_base.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/sites.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/timecmd.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/user.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/user_auth_policy.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/user_auth_silo.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/user_check_password_script.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/user_generate_csr.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/user_get_kerberos_ticket.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/user_getpassword_gmsa.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/user_keytrust.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/user_virtualCryptSHA.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/user_virtualCryptSHA_base.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/user_virtualCryptSHA_gpg.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/user_virtualCryptSHA_userPassword.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/user_wdigest.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/visualize.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samba_tool/visualize_drs.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samdb.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/samdb_api.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/sddl.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/sddl_conditional_ace.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/security.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/security_descriptors.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/segfault.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/sid_strings.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/smb.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/smb1posix.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/smb2symlink.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/smb3unix.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/smbconf.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/smb-notify.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/smbd_base.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/smbd_fuzztest.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/source.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/source_chars.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/strings.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/subunitrun.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/tdb_util.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/token_factory.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/tpm20_rsakey_blob.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/upgrade.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/upgradeprovision.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/upgradeprovisionneeddc.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/usage.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/varlink/__pycache__/base.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/varlink/__pycache__/getgrouprecord.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/varlink/__pycache__/getmemberships.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/varlink/__pycache__/getuserrecord.*.pyc"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/varlink/base.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/varlink/getgrouprecord.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/varlink/getmemberships.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/varlink/getuserrecord.py"
  "opt:python3-%{name}-test:%{python3_sitearch}/samba/tests/xattr.py"
  "opt:test:%{_bindir}/gentest"
  "opt:test:%{_bindir}/locktest"
  "opt:test:%{_bindir}/masktest"
  "opt:test:%{_bindir}/ndrdump"
  "opt:test:%{_bindir}/smbtorture"
  "opt:test:%{_mandir}/man1/gentest.1*"
  "opt:test:%{_mandir}/man1/locktest.1*"
  "opt:test:%{_mandir}/man1/masktest.1*"
  "opt:test:%{_mandir}/man1/ndrdump.1*"
  "opt:test:%{_mandir}/man1/smbtorture.1*"
  "opt:test-libs:%{_libdir}/samba/libdlz-bind9-for-torture-private-samba.so"
  "opt:test-libs:%{_libdir}/samba/libdsdb-module-private-samba.so"
  "opt:usershares:%{_sysconfdir}/samba/usershares.conf"
  "opt:usershares:%{_sysusersdir}/samba-usershares.conf"
  "opt:winbind:%{_libdir}/samba/idmap"
  "opt:winbind:%{_libdir}/samba/nss_info"
  "opt:winbind:%{_libdir}/samba/libnss-info-private-samba.so"
  "opt:winbind:%{_libdir}/samba/libidmap-private-samba.so"
  "opt:winbind:%{_sbindir}/winbindd"
  "opt:winbind:%{_sysusersdir}/samba-winbind.conf"
  "opt:winbind:%{_unitdir}/winbind.service"
  "opt:winbind:%{_prefix}/lib/NetworkManager"
  "opt:winbind:%{_mandir}/man8/winbindd.8*"
  "opt:winbind:%{_mandir}/man8/idmap_*.8*"
  "opt:winbind-clients:%{_bindir}/ntlm_auth"
  "opt:winbind-clients:%{_bindir}/wbinfo"
  "opt:winbind-clients:%{_libdir}/samba/krb5/winbind_krb5_localauth.so"
  "opt:winbind-clients:%{_mandir}/man1/ntlm_auth.1.gz"
  "opt:winbind-clients:%{_mandir}/man1/wbinfo.1*"
  "opt:winbind-clients:%{_mandir}/man8/winbind_krb5_localauth.8*"
  "opt:winbind-krb5-locator:%{_libdir}/samba/krb5/winbind_krb5_locator.so"
  "opt:winbind-krb5-locator:%{_libdir}/samba/krb5/async_dns_krb5_locator.so"
  "opt:winbind-krb5-locator:%{_mandir}/man8/winbind_krb5_locator.8*"
  "opt:winbind-modules:%{_libdir}/libnss_winbind.so*"
  "opt:winbind-modules:%{_libdir}/libnss_wins.so*"
  "opt:winbind-modules:%{_libdir}/security/pam_winbind.so"
  "opt:winbind-modules:%{_sysconfdir}/security/pam_winbind.conf"
  "opt:winbind-modules:%{_mandir}/man5/pam_winbind.conf.5*"
  "opt:winbind-modules:%{_mandir}/man8/pam_winbind.8*"
  "opt:winbind-modules:%{_datadir}/locale/*/LC_MESSAGES/pam_winbind.mo"
  "opt:ctdb:%{_sysconfdir}/ctdb/ctdb.conf"
  "opt:ctdb:%{_sysconfdir}/ctdb/notify.sh"
  "opt:ctdb:%{_sysconfdir}/ctdb/debug-hung-script.sh"
  "opt:ctdb:%{_sysconfdir}/ctdb/ctdb-backup-persistent-tdbs.sh"
  "opt:ctdb:%{_sysconfdir}/ctdb/ctdb-crash-cleanup.sh"
  "opt:ctdb:%{_sysconfdir}/ctdb/debug_locks.sh"
  "opt:ctdb:%{_sysconfdir}/ctdb/functions"
  "opt:ctdb:%{_sysconfdir}/ctdb/nfs-linux-kernel-callout"
  "opt:ctdb:%{_sysconfdir}/ctdb/events/notification/README"
  "opt:ctdb:%{_sysconfdir}/ctdb/nfs-checks.d/README"
  "opt:ctdb:%{_sysconfdir}/ctdb/nfs-checks.d/00.portmapper.check"
  "opt:ctdb:%{_sysconfdir}/ctdb/nfs-checks.d/10.status.check"
  "opt:ctdb:%{_sysconfdir}/ctdb/nfs-checks.d/20.nfs.check"
  "opt:ctdb:%{_sysconfdir}/ctdb/nfs-checks.d/30.nlockmgr.check"
  "opt:ctdb:%{_sysconfdir}/ctdb/nfs-checks.d/40.mountd.check"
  "opt:ctdb:%{_sysconfdir}/ctdb/nfs-checks.d/50.rquotad.check"
  "opt:ctdb:%{_sbindir}/ctdbd"
  "opt:ctdb:%{_bindir}/ctdb"
  "opt:ctdb:%{_bindir}/ctdb_diagnostics"
  "opt:ctdb:%{_bindir}/ltdbtool"
  "opt:ctdb:%{_bindir}/onnode"
  "opt:ctdb:%{_bindir}/ping_pong"
  "opt:ctdb:%{_libexecdir}/ctdb/ctdb-config"
  "opt:ctdb:%{_libexecdir}/ctdb/ctdb-event"
  "opt:ctdb:%{_libexecdir}/ctdb/ctdb-eventd"
  "opt:ctdb:%{_libexecdir}/ctdb/ctdb_killtcp"
  "opt:ctdb:%{_libexecdir}/ctdb/ctdb_lock_helper"
  "opt:ctdb:%{_libexecdir}/ctdb/ctdb_lvs"
  "opt:ctdb:%{_libexecdir}/ctdb/ctdb_mutex_fcntl_helper"
  "opt:ctdb:%{_libexecdir}/ctdb/ctdb_natgw"
  "opt:ctdb:%{_libexecdir}/ctdb/ctdb-path"
  "opt:ctdb:%{_libexecdir}/ctdb/ctdb_recovery_helper"
  "opt:ctdb:%{_libexecdir}/ctdb/ctdb_smnotify_helper"
  "opt:ctdb:%{_libexecdir}/ctdb/ctdb_takeover_helper"
  "opt:ctdb:%{_libexecdir}/ctdb/statd_callout"
  "opt:ctdb:%{_libexecdir}/ctdb/statd_callout_helper"
  "opt:ctdb:%{_libexecdir}/ctdb/tdb_mutex_check"
  "opt:ctdb:%{_mandir}/man1/ctdb.1.gz"
  "opt:ctdb:%{_mandir}/man1/ctdb_diagnostics.1.gz"
  "opt:ctdb:%{_mandir}/man1/ctdbd.1.gz"
  "opt:ctdb:%{_mandir}/man1/onnode.1.gz"
  "opt:ctdb:%{_mandir}/man1/ltdbtool.1.gz"
  "opt:ctdb:%{_mandir}/man1/ping_pong.1.gz"
  "opt:ctdb:%{_mandir}/man5/ctdb.conf.5.gz"
  "opt:ctdb:%{_mandir}/man5/ctdb-script.options.5.gz"
  "opt:ctdb:%{_mandir}/man5/ctdb.sysconfig.5.gz"
  "opt:ctdb:%{_mandir}/man7/ctdb.7.gz"
  "opt:ctdb:%{_mandir}/man7/ctdb-tunables.7.gz"
  "opt:ctdb:%{_mandir}/man7/ctdb-statistics.7.gz"
  "opt:ctdb:%{_tmpfilesdir}/ctdb.conf"
  "opt:ctdb:%{_unitdir}/ctdb.service"
  "opt:ctdb:%{_datadir}/ctdb/events/legacy/00.ctdb.script"
  "opt:ctdb:%{_datadir}/ctdb/events/legacy/01.reclock.script"
  "opt:ctdb:%{_datadir}/ctdb/events/legacy/05.system.script"
  "opt:ctdb:%{_datadir}/ctdb/events/legacy/10.interface.script"
  "opt:ctdb:%{_datadir}/ctdb/events/legacy/11.natgw.script"
  "opt:ctdb:%{_datadir}/ctdb/events/legacy/11.routing.script"
  "opt:ctdb:%{_datadir}/ctdb/events/legacy/13.per_ip_routing.script"
  "opt:ctdb:%{_datadir}/ctdb/events/legacy/15.network.script"
  "opt:ctdb:%{_datadir}/ctdb/events/legacy/20.multipathd.script"
  "opt:ctdb:%{_datadir}/ctdb/events/legacy/31.clamd.script"
  "opt:ctdb:%{_datadir}/ctdb/events/legacy/40.vsftpd.script"
  "opt:ctdb:%{_datadir}/ctdb/events/legacy/41.httpd.script"
  "opt:ctdb:%{_datadir}/ctdb/events/legacy/46.update-keytabs.script"
  "opt:ctdb:%{_datadir}/ctdb/events/legacy/47.samba-dcerpcd.script"
  "opt:ctdb:%{_datadir}/ctdb/events/legacy/48.netbios.script"
  "opt:ctdb:%{_datadir}/ctdb/events/legacy/49.winbind.script"
  "opt:ctdb:%{_datadir}/ctdb/events/legacy/50.samba.script"
  "opt:ctdb:%{_datadir}/ctdb/events/legacy/60.nfs.script"
  "opt:ctdb:%{_datadir}/ctdb/events/legacy/70.iscsi.script"
  "opt:ctdb:%{_datadir}/ctdb/events/legacy/91.lvs.script"
  "opt:ctdb:%{_datadir}/ctdb/events/legacy/95.database.script"
  "opt:ctdb:%{_datadir}/ctdb/scripts/winbind_ctdb_updatekeytab.sh"
  "opt:ctdb-pcp-pmda:%{_localstatedir}/lib/pcp/pmdas/ctdb/Install"
  "opt:ctdb-pcp-pmda:%{_localstatedir}/lib/pcp/pmdas/ctdb/README"
  "opt:ctdb-pcp-pmda:%{_localstatedir}/lib/pcp/pmdas/ctdb/Remove"
  "opt:ctdb-pcp-pmda:%{_localstatedir}/lib/pcp/pmdas/ctdb/domain.h"
  "opt:ctdb-pcp-pmda:%{_localstatedir}/lib/pcp/pmdas/ctdb/help"
  "opt:ctdb-pcp-pmda:%{_localstatedir}/lib/pcp/pmdas/ctdb/pmdactdb"
  "opt:ctdb-pcp-pmda:%{_localstatedir}/lib/pcp/pmdas/ctdb/pmns"
  "opt:ctdb-etcd-mutex:%{_libexecdir}/ctdb/ctdb_etcd_lock"
  "opt:ctdb-etcd-mutex:%{_mandir}/man7/ctdb-etcd.7.gz"
  "opt:winexe:%{_bindir}/winexe"
  "opt:winexe:%{_mandir}/man1/winexe.1.gz"
  "opt:prometheus:%{_bindir}/smb_prometheus_endpoint"
  "opt:prometheus:%{_mandir}/man8/smb_prometheus_endpoint.8.gz"
  "opt:libldb:%{_libdir}/libldb.so.*"
  "opt:libldb:%{_libdir}/samba/libldb-key-value-private-samba.so"
  "opt:libldb:%{_libdir}/samba/libldb-tdb-err-map-private-samba.so"
  "opt:libldb:%{_libdir}/samba/libldb-tdb-int-private-samba.so"
  "opt:libldb:%{_libdir}/samba/libldb-mdb-int-private-samba.so"
  "opt:libldb:%{_libdir}/samba/ldb/asq.so"
  "opt:libldb:%{_libdir}/samba/ldb/ldb.so"
  "opt:libldb:%{_libdir}/samba/ldb/mdb.so"
  "opt:libldb:%{_libdir}/samba/ldb/paged_searches.so"
  "opt:libldb:%{_libdir}/samba/ldb/rdn_name.so"
  "opt:libldb:%{_libdir}/samba/ldb/sample.so"
  "opt:libldb:%{_libdir}/samba/ldb/server_sort.so"
  "opt:libldb:%{_libdir}/samba/ldb/skel.so"
  "opt:libldb:%{_libdir}/samba/ldb/tdb.so"
  "opt:libldb-devel:%{_includedir}/samba-4.0/ldb_module.h"
  "opt:libldb-devel:%{_includedir}/samba-4.0/ldb_handlers.h"
  "opt:libldb-devel:%{_includedir}/samba-4.0/ldb_errors.h"
  "opt:libldb-devel:%{_includedir}/samba-4.0/ldb_version.h"
  "opt:libldb-devel:%{_includedir}/samba-4.0/ldb.h"
  "opt:libldb-devel:%{_libdir}/libldb.so"
  "opt:libldb-devel:%{_libdir}/pkgconfig/ldb.pc"
  "opt:libldb-devel:%{_mandir}/man3/ldb*.gz"
  "opt:libldb-devel:%{_mandir}/man3/ldif*.gz"
  "opt:ldb-tools:%{_bindir}/ldbadd"
  "opt:ldb-tools:%{_bindir}/ldbdel"
  "opt:ldb-tools:%{_bindir}/ldbedit"
  "opt:ldb-tools:%{_bindir}/ldbmodify"
  "opt:ldb-tools:%{_bindir}/ldbrename"
  "opt:ldb-tools:%{_bindir}/ldbsearch"
  "opt:ldb-tools:%{_libdir}/samba/libldb-cmdline-private-samba.so"
  "opt:ldb-tools:%{_mandir}/man1/ldbadd.1.*"
  "opt:ldb-tools:%{_mandir}/man1/ldbdel.1.*"
  "opt:ldb-tools:%{_mandir}/man1/ldbedit.1.*"
  "opt:ldb-tools:%{_mandir}/man1/ldbmodify.1.*"
  "opt:ldb-tools:%{_mandir}/man1/ldbrename.1.*"
  "opt:ldb-tools:%{_mandir}/man1/ldbsearch.1.*"
  "opt:python3-ldb:%{python3_sitearch}/ldb.cpython-*.so"
  "opt:python3-ldb:%{_libdir}/samba/libpyldb-util.cpython-*-private-samba.so"
  "opt:python3-ldb:%{python3_sitearch}/_ldb_text.py"
  "opt:python3-ldb:%{python3_sitearch}/__pycache__/_ldb_text.cpython-*.py*"
)
%oreon_autosplit "${oreon_split_args[@]}"

%check
%if %{with testsuite}
if [ "$(df --portability --print-type "$(pwd)" | grep -c ext4)" == "1" ]; then
    cat > selftest/knownfail.d/oreon%{dist} << EOF
^samba3.smb2.timestamps.time_t_15032385535
^samba3.smb2.timestamps.time_t_10000000000
^samba3.smb2.timestamps.time_t_4294967295
EOF
fi

echo
echo "Content of selftest/knownfail.d/oreon%{dist}:"
cat selftest/knownfail.d/oreon%{dist} || true

cat >> selftest/skip << EOF
^samba3.rpc.spoolss.printserver
^samba4.nbt.dgram
EOF

echo
echo "Content of selftest/skip:"
cat selftest/skip

export TDB_NO_FSYNC=1
export NMBD_DONT_LOG_STDOUT=1
export SMBD_DONT_LOG_STDOUT=1
export WINBINDD_DONT_LOG_STDOUT=1
export SAMBA_DCERPCD_DONT_LOG_STDOUT=1
%if "x%{?SAMBA_TESTS}" != "x"
%{__make} %{?_smp_mflags} test FAIL_IMMEDIATELY=1 TESTS="%{SAMBA_TESTS}"
%else
%{__make} %{?_smp_mflags} test FAIL_IMMEDIATELY=1
%endif
%endif

%if !%{with testsuite}
%post
%systemd_post samba-bgqd.service
%systemd_post smb.service
%systemd_post nmb.service

%preun
%systemd_preun samba-bgqd.service
%systemd_preun smb.service
%systemd_preun nmb.service

%postun
%systemd_postun_with_restart samba-bgqd.service
%systemd_postun_with_restart smb.service
%systemd_postun_with_restart nmb.service

%pre common
%sysusers_create_compat %{SOURCE16}

%post common
%{?ldconfig}
%tmpfiles_create %{_tmpfilesdir}/samba.conf
if [ -d /var/cache/samba ]; then
    mv /var/cache/samba/netsamlogon_cache.tdb /var/lib/samba/ 2>/dev/null
    mv /var/cache/samba/winbindd_cache.tdb /var/lib/samba/ 2>/dev/null
    rm -rf /var/cache/samba/
    ln -sf /var/cache/samba /var/lib/samba/
fi

%post client
%{_sbindir}/update-alternatives --install %{_libexecdir}/samba/cups_backend_smb \
    cups_backend_smb \
    %{_bindir}/smbspool 10

%postun client
if [ $1 -eq 0 ] ; then
    %{_sbindir}/update-alternatives --remove cups_backend_smb %{_bindir}/smbspool
fi

%ldconfig_scriptlets client-libs

%ldconfig_scriptlets ndr-libs

%if %{with dc}
%ldconfig_scriptlets dc-libs

%post dc
%systemd_post samba.service

%preun dc
%systemd_preun samba.service

%postun dc
%systemd_postun_with_restart samba.service
%endif

%post krb5-printing
%{_sbindir}/update-alternatives --install %{_libexecdir}/samba/cups_backend_smb \
    cups_backend_smb \
    %{_libexecdir}/samba/smbspool_krb5_wrapper 50

%postun krb5-printing
if [ $1 -eq 0 ] ; then
    %{_sbindir}/update-alternatives --remove cups_backend_smb %{_libexecdir}/samba/smbspool_krb5_wrapper
fi

%ldconfig_scriptlets libs

%if %{with libsmbclient}
%ldconfig_scriptlets -n libsmbclient
%endif

%if %{with libwbclient}
%pre -n libwbclient
if [ $1 -gt 1 ] ; then
    rm -rf %{_libdir}/samba/wbclient/ 2>/dev/null
    rm -f /etc/alternatives/libwbclient.so* 2>/dev/null
    rm -f /var/lib/alternatives/libwbclient.so* 2>/dev/null
fi
%{?ldconfig}
%endif

%ldconfig_scriptlets test

%pre usershares
%sysusers_create_compat %{SOURCE17}

%pre winbind
%sysusers_create_compat %{SOURCE18}

%post winbind
%systemd_post winbind.service

%preun winbind
%systemd_preun winbind.service

%postun winbind
%systemd_postun_with_restart winbind.service

%postun winbind-krb5-locator
if [ "$1" -ge "1" ]; then
        if [ "`readlink %{_sysconfdir}/alternatives/winbind_krb5_locator.so`" == "%{_libdir}/samba/krb5/winbind_krb5_locator.so" ]; then
                %{_sbindir}/update-alternatives --set winbind_krb5_locator.so %{_libdir}/samba/krb5/winbind_krb5_locator.so
        fi
fi

%post winbind-krb5-locator
%{_sbindir}/update-alternatives --install %{_libdir}/krb5/plugins/libkrb5/winbind_krb5_locator.so \
                                winbind_krb5_locator.so %{_libdir}/samba/krb5/winbind_krb5_locator.so 10

%preun winbind-krb5-locator
if [ $1 -eq 0 ]; then
        %{_sbindir}/update-alternatives --remove winbind_krb5_locator.so %{_libdir}/samba/krb5/winbind_krb5_locator.so
fi

%ldconfig_scriptlets winbind-modules

%if %{with clustering}
%post -n ctdb
/usr/bin/systemd-tmpfiles --create %{_tmpfilesdir}/ctdb.conf
%systemd_post ctdb.service

%preun -n ctdb
%systemd_preun ctdb.service

%postun -n ctdb
%systemd_postun_with_restart ctdb.service
%endif

%ldconfig_scriptlets -n libldb
%ldconfig_scriptlets -n python3-ldb

%oreon_files
%doc examples/autofs examples/LDAP examples/misc
%doc examples/printer-accounting examples/printing
%doc packaging/README.downgrade
%if %{with dc}
%endif
%dir %{_libdir}/samba/auth
%dir %{_libdir}/samba/vfs
%if %{with dc}
%endif
%dir %{_libexecdir}/samba
%dir %{_datadir}/samba
%dir %{_datadir}/samba/mdssvc
%dir %{_sysconfdir}/openldap/schema
%attr(775,root,printadmin) %dir /var/lib/samba/drivers

%oreon_files client
%doc source3/client/README.smbspool
%dir %{_libexecdir}/samba
%ghost %{_libexecdir}/samba/cups_backend_smb
%if %{with includelibs}
%endif

%oreon_files core-libs
%dir %{_libdir}/samba

%oreon_files ndr-libs

%oreon_files client-libs
%dir %{_libdir}/samba/ldb
%dir %{_libdir}/samba/pdb
%if %{without libwbclient}
%endif
%if %{without libsmbclient}
%endif
%if %{with includelibs}
%endif

%oreon_files common
%doc README.md WHATSNEW.txt
%license COPYING
%dir %{_sysconfdir}/logrotate.d/
%attr(0700,root,root) %dir /var/log/samba
%attr(0700,root,root) %dir /var/log/samba/old
%ghost %dir /run/samba
%ghost %dir /run/winbindd
%dir /var/lib/samba
%dir /var/lib/samba/certs
%attr(700,root,root) %dir /var/lib/samba/private
%attr(700,root,root) %dir /var/lib/samba/private/certs
%dir /var/lib/samba/lock
%attr(755,root,root) %dir %{_sysconfdir}/samba

%oreon_files common-tools

%oreon_files tools

%oreon_files dcerpc
%dir %{_libexecdir}/samba
%if %{with dc}

%oreon_files dc
%dir %{_libdir}/samba/gensec
%dir /var/lib/samba/sysvol
%dir %{_datadir}/samba/admx
%dir %{_datadir}/samba/admx/en-US
%dir %{_datadir}/samba/admx/ru-RU

%oreon_files dc-provision
%license source4/setup/ad-schema/licence.txt
%endif

%oreon_files dc-libs
%if %{with dc}
%dir %{_libdir}/samba/process_model
%dir %{_libdir}/samba/service

%oreon_files dc-bind-dlz
%attr(770,root,named) %dir /var/lib/samba/bind-dns
%dir %{_libdir}/samba/bind9
%endif

%oreon_files devel
%dir %{_includedir}/samba-4.0/ndr
%dir %{_includedir}/samba-4.0/util
%if %{with dc}
%endif
%if %{without libsmbclient}
%endif
%if %{without libwbclient}
%endif
%if %{with vfs_io_uring}

%oreon_files vfs-iouring
%endif
%if %{with vfs_glusterfs}

%oreon_files vfs-glusterfs
%endif

%oreon_files gpupdate

%oreon_files krb5-printing

%oreon_files ldb-ldap-modules

%oreon_files libs

%oreon_files -n libnetapi

%oreon_files -n libnetapi-devel
%if %{with libsmbclient}

%oreon_files -n libsmbclient

%oreon_files -n libsmbclient-devel
%endif
%if %{with libwbclient}

%oreon_files -n libwbclient

%oreon_files -n libwbclient-devel
%endif

%oreon_files pidl
%doc pidl/README
%dir %{perl_vendorlib}/Parse
%dir %{perl_vendorlib}/Parse/Pidl
%dir %{perl_vendorlib}/Parse/Pidl/Wireshark
%dir %{perl_vendorlib}/Parse/Pidl/Samba3
%dir %{perl_vendorlib}/Parse/Pidl/Samba4
%dir %{perl_vendorlib}/Parse/Pidl/Samba4/COM
%dir %{perl_vendorlib}/Parse/Pidl/Samba4/NDR

%oreon_files -n python3-%{name}
%dir %{python3_sitearch}/samba/
%dir %{python3_sitearch}/samba/__pycache__
%dir %{python3_sitearch}/samba/dcerpc
%dir %{python3_sitearch}/samba/dcerpc/__pycache__
%dir %{python3_sitearch}/samba/domain
%dir %{python3_sitearch}/samba/domain/__pycache__
%dir %{python3_sitearch}/samba/domain/models
%dir %{python3_sitearch}/samba/domain/models/__pycache__
%dir %{python3_sitearch}/samba/emulate
%dir %{python3_sitearch}/samba/emulate/__pycache__
%dir %{python3_sitearch}/samba/gp
%dir %{python3_sitearch}/samba/gp/__pycache__
%dir %{python3_sitearch}/samba/gp/util
%dir %{python3_sitearch}/samba/gp/util/__pycache__
%dir %{python3_sitearch}/samba/gp_parse
%dir %{python3_sitearch}/samba/gp_parse/__pycache__
%dir %{python3_sitearch}/samba/netcmd
%dir %{python3_sitearch}/samba/netcmd/__pycache__
%dir %{python3_sitearch}/samba/netcmd/domain
%dir %{python3_sitearch}/samba/netcmd/domain/__pycache__
%dir %{python3_sitearch}/samba/netcmd/domain/auth
%dir %{python3_sitearch}/samba/netcmd/domain/auth/__pycache__
%dir %{python3_sitearch}/samba/netcmd/domain/auth/policy
%dir %{python3_sitearch}/samba/netcmd/domain/auth/policy/__pycache__
%dir %{python3_sitearch}/samba/netcmd/domain/auth/silo
%dir %{python3_sitearch}/samba/netcmd/domain/auth/silo/__pycache__
%dir %{python3_sitearch}/samba/netcmd/domain/claim
%dir %{python3_sitearch}/samba/netcmd/domain/claim/__pycache__
%dir %{python3_sitearch}/samba/netcmd/domain/kds
%dir %{python3_sitearch}/samba/netcmd/domain/kds/__pycache__
%dir %{python3_sitearch}/samba/netcmd/service_account
%dir %{python3_sitearch}/samba/netcmd/service_account/__pycache__
%dir %{python3_sitearch}/samba/netcmd/user
%dir %{python3_sitearch}/samba/netcmd/user/auth
%dir %{python3_sitearch}/samba/netcmd/user/auth/__pycache__
%dir %{python3_sitearch}/samba/netcmd/user/__pycache__
%dir %{python3_sitearch}/samba/netcmd/user/readpasswords
%dir %{python3_sitearch}/samba/netcmd/user/readpasswords/__pycache__
%dir %{python3_sitearch}/samba/samba3
%dir %{python3_sitearch}/samba/samba3/__pycache__
%dir %{python3_sitearch}/samba/subunit
%dir %{python3_sitearch}/samba/subunit/__pycache__
%if %{with includelibs}
%endif

%oreon_files -n python3-%{name}-dc
%if %{with dc}
%endif
%dir %{python3_sitearch}/samba/kcc
%dir %{python3_sitearch}/samba/kcc/__pycache__
%dir %{python3_sitearch}/samba/provision
%dir %{python3_sitearch}/samba/provision/__pycache__

%oreon_files -n python3-%{name}-test
%dir %{python3_sitearch}/samba/tests
%dir %{python3_sitearch}/samba/tests/__pycache__
%dir %{python3_sitearch}/samba/tests/blackbox
%dir %{python3_sitearch}/samba/tests/blackbox/__pycache__
%dir %{python3_sitearch}/samba/tests/dcerpc
%dir %{python3_sitearch}/samba/tests/dcerpc/__pycache__
%dir %{python3_sitearch}/samba/tests/dns_forwarder_helpers
%dir %{python3_sitearch}/samba/tests/emulate
%dir %{python3_sitearch}/samba/tests/emulate/__pycache__
%dir %{python3_sitearch}/samba/tests/kcc
%dir %{python3_sitearch}/samba/tests/kcc/__pycache__
%dir %{python3_sitearch}/samba/tests/krb5
%dir %{python3_sitearch}/samba/tests/krb5/__pycache__
%dir %{python3_sitearch}/samba/tests/ndr
%dir %{python3_sitearch}/samba/tests/ndr/__pycache__
%dir %{python3_sitearch}/samba/tests/nss
%dir %{python3_sitearch}/samba/tests/nss/__pycache__
%dir %{python3_sitearch}/samba/tests/samba_tool
%dir %{python3_sitearch}/samba/tests/samba_tool/__pycache__
%dir %{python3_sitearch}/samba/tests/varlink
%dir %{python3_sitearch}/samba/tests/varlink/__pycache__

%oreon_files test

%oreon_files test-libs
%if %{with dc}
%else
%endif

%oreon_files usershares
%attr(1770,root,usershares) %dir /var/lib/samba/usershares

%oreon_files winbind
%attr(750,root,wbpriv) %dir /var/lib/samba/winbindd_privileged

%oreon_files winbind-clients

%oreon_files winbind-krb5-locator
%ghost %{_libdir}/krb5/plugins/libkrb5/winbind_krb5_locator.so
%dir %{_libdir}/samba/krb5

%oreon_files winbind-modules
%if %{with clustering}

%oreon_files -n ctdb
%doc ctdb/README
%doc ctdb/doc/examples
%config(noreplace, missingok) %{_sysconfdir}/sysconfig/ctdb
%dir %{_sysconfdir}/ctdb
%ghost %{_sysconfdir}/ctdb/statd-callout
%dir %{_sysconfdir}/ctdb/events
%dir %{_sysconfdir}/ctdb/events/legacy
%dir %{_sysconfdir}/ctdb/events/notification
%dir %{_sysconfdir}/ctdb/nfs-checks.d
%dir %{_libexecdir}/ctdb
%dir %{_localstatedir}/lib/ctdb/
%dir %{_localstatedir}/lib/ctdb/persistent
%dir %{_localstatedir}/lib/ctdb/state
%dir %{_localstatedir}/lib/ctdb/volatile
%ghost %dir /run/ctdb
%dir %{_datadir}/ctdb
%dir %{_datadir}/ctdb/events
%dir %{_datadir}/ctdb/events/legacy/
%dir %{_datadir}/ctdb/scripts
%if %{with pcp_pmda}

%oreon_files -n ctdb-pcp-pmda
%dir %{_localstatedir}/lib/pcp/pmdas/ctdb
%endif
%if %{with etcd_mutex}

%oreon_files -n ctdb-etcd-mutex
%endif
%endif
%if %{with winexe}

%oreon_files winexe
%endif
%if %{with prometheus}

%oreon_files prometheus
%endif

%oreon_files -n libldb
%license lib/ldb/LICENSE
%dir %{_libdir}/samba
%if %{with lmdb}
%endif
%dir %{_libdir}/samba/ldb
%if %{with lmdb}
%endif

%oreon_files -n libldb-devel

%oreon_files -n ldb-tools

%oreon_files -n python3-ldb
%endif


%changelog
%autochangelog
