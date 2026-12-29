# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash dc40c20fbfc559629155980c58e71e3565a127775129715e765e6ec940f5b774
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

%bcond_with externalfuse

Name:           ntfs-3g
Epoch:          2
Version:        2026.12.17
Release:        1%{?dist}
Summary:        Linux NTFS userspace driver
License:        GPL-2.0-or-later
URL:            https://github.com/tuxera/ntfs-3g
Source0:        https://tuxera.com/opensource/%{name}_ntfsprogs-%{version}%{?subver}.tgz
Patch0:         ntfs-3g_ntfsprogs-2011.10.9-RC-ntfsck-unsupported-return-0.patch

BuildRequires: oreon-rpm-macros
BuildRequires:  make
BuildRequires:  clang
BuildRequires:  gnutls-devel
BuildRequires:  libattr-devel
BuildRequires:  hwinfo-devel
%if %{with externalfuse}
BuildRequires:  fuse-devel
Requires:       fuse
%endif
BuildRequires:  libconfig-devel
BuildRequires:  libgcrypt-devel
BuildRequires:  libtool
BuildRequires:  libuuid-devel
Requires:       %{name}-libs%{?_isa} = %{epoch}:%{version}-%{release}
Provides:       ntfsprogs-fuse = %{epoch}:%{version}-%{release}
Obsoletes:      ntfsprogs-fuse < %{epoch}:%{version}-%{release}
Provides:       fuse-ntfs-3g = %{epoch}:%{version}-%{release}
Recommends:     ntfs-3g-system-compression

%description
NTFS-3G is a stable, open source, GPL licensed, POSIX, read/write NTFS
driver for Linux and many other operating systems. It provides safe
handling of the Windows XP, Windows Server 2003, Windows 2000, Windows
Vista, Windows Server 2008 and Windows 7 NTFS file systems. NTFS-3G can
create, remove, rename, move files, directories, hard links, and streams;
it can read and write normal and transparently compressed files, including
streams and sparse files; it can handle special files like symbolic links,
devices, and FIFOs, ACL, extended attributes; moreover it provides full
file access right and ownership support.

%package libs
Summary:        Runtime libraries for ntfs-3g

%description libs
Libraries for applications to use ntfs-3g functionality.

%package devel
Summary:        Development files and libraries for ntfs-3g
Requires:       %{name}-libs%{?_isa} = %{epoch}:%{version}-%{release}
Provides:       ntfsprogs-devel = %{epoch}:%{version}-%{release}
Obsoletes:      ntfsprogs-devel < 2.0.0-17

%description devel
Headers and libraries for developing applications that use ntfs-3g
functionality.

%package -n ntfsprogs
Summary:        NTFS filesystem libraries and utilities
Requires:       %{name}-libs%{?_isa} = %{epoch}:%{version}-%{release}
Provides:       ntfsprogs-gnomevfs = %{epoch}:%{version}-%{release}
Obsoletes:      ntfsprogs-gnomevfs < %{epoch}:%{version}-%{release}
Obsoletes:      ntfsprogs < 2.0.0-17

%description -n ntfsprogs
The ntfsprogs package currently consists of a library and utilities such as
mkntfs, ntfscat, ntfsls, ntfsresize, and ntfsundelete (for a full list of
included utilities see man 8 ntfsprogs after installation).

%prep
%oreon_sha256
%autosetup -n %{name}-%{version}%{?subver} -p1

%build
CFLAGS="%{optflags} -D_FILE_OFFSET_BITS=64"
%configure \
	--disable-static \
	--disable-ldconfig \
%if %{with externalfuse}
	--with-fuse=external \
%endif
	--exec-prefix=/ \
	--enable-posix-acls \
	--enable-xattr-mappings \
	--enable-crypto \
	--enable-extras \
	--enable-quarantined
%make_build LIBTOOL=%{_bindir}/libtool

%install
%make_install LIBTOOL=%{_bindir}/libtool

find %{buildroot} -type f -name "*.la" -delete -print
rm -rf %{buildroot}%{_libdir}/*.a

rm -rf %{buildroot}/%{_sbindir}/mount.ntfs-3g
cp -a %{buildroot}/%{_bindir}/ntfs-3g %{buildroot}/%{_sbindir}/mount.ntfs-3g

pushd %{buildroot}/%{_bindir}
ln -s ntfs-3g ntfsmount
popd
pushd %{buildroot}/%{_sbindir}
ln -s mount.ntfs-3g mount.ntfs-fuse
ln -s mount.ntfs-3g mount.ntfs
ln -s ntfs-3g ntfs-3g-mount
ln -s ../bin/ntfsck fsck.ntfs
popd

mv %{buildroot}/sbin/* %{buildroot}/%{_sbindir}
rmdir %{buildroot}/sbin

rm -rf %{buildroot}%{_defaultdocdir}/%{name}/README
%oreon_autosplit \
  main:%{_mandir}/man8/ntfs-3g* \
  opt:libs:%{_libdir}/libntfs-3g.so.* \
  opt:ntfsprogs:%{_bindir}/ntfscat \
  opt:ntfsprogs:%{_bindir}/ntfscluster \
  opt:ntfsprogs:%{_bindir}/ntfscmp \
  opt:ntfsprogs:%{_bindir}/ntfsfix \
  opt:ntfsprogs:%{_bindir}/ntfsinfo \
  opt:ntfsprogs:%{_bindir}/ntfsls \
  opt:ntfsprogs:%{_bindir}/ntfssecaudit \
  opt:ntfsprogs:%{_bindir}/ntfsusermap \
  opt:ntfsprogs:%{_bindir}/ntfsck \
  opt:ntfsprogs:%{_bindir}/ntfsdecrypt \
  opt:ntfsprogs:%{_bindir}/ntfsdump_logfile \
  opt:ntfsprogs:%{_bindir}/ntfsfallocate \
  opt:ntfsprogs:%{_bindir}/ntfsmftalloc \
  opt:ntfsprogs:%{_bindir}/ntfsmove \
  opt:ntfsprogs:%{_bindir}/ntfsrecover \
  opt:ntfsprogs:%{_bindir}/ntfstruncate \
  opt:ntfsprogs:%{_bindir}/ntfswipe \
  opt:ntfsprogs:%{_sbindir}/fsck.ntfs \
  opt:ntfsprogs:%{_sbindir}/mkfs.ntfs \
  opt:ntfsprogs:%{_sbindir}/mkntfs \
  opt:ntfsprogs:%{_sbindir}/ntfsclone \
  opt:ntfsprogs:%{_sbindir}/ntfscp \
  opt:ntfsprogs:%{_sbindir}/ntfslabel \
  opt:ntfsprogs:%{_sbindir}/ntfsresize \
  opt:ntfsprogs:%{_sbindir}/ntfsundelete \
  opt:ntfsprogs:%{_mandir}/man8/mkntfs.8* \
  opt:ntfsprogs:%{_mandir}/man8/mkfs.ntfs.8* \
  opt:ntfsprogs:%{_mandir}/man8/ntfs[^m][^o]*.8*

%ldconfig_scriptlets libs

%oreon_files
%doc AUTHORS ChangeLog CREDITS NEWS README
%license COPYING

%oreon_files libs
%license COPYING

%oreon_files devel

%oreon_files -n ntfsprogs
%doc AUTHORS CREDITS ChangeLog NEWS README
%license COPYING

%changelog
%autochangelog
