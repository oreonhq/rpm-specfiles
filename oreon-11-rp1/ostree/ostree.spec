# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 164b8226aea6a0e6601036de02a5e3b62307bae25890ed557fb4e19020bd5974

%bcond_with check
Name: ostree
Version: 2026.6
Release: 1%{?dist}
Summary: Operating system and container binary deployment
License: LGPL-2.0-or-later
URL: https://ostreedev.github.io/ostree
Source0: https://github.com/ostreedev/ostree/releases/download/v%{version}/libostree-%{version}.tar.xz

BuildRequires: oreon-rpm-macros
BuildRequires: make
BuildRequires: gcc
BuildRequires: pkgconfig
BuildRequires: bison
BuildRequires: gtk-doc
BuildRequires: gobject-introspection
BuildRequires: pkgconfig(gio-unix-2.0)
BuildRequires: pkgconfig(libcurl)
BuildRequires: pkgconfig(libsoup-3.0)
BuildRequires: pkgconfig(libarchive)
BuildRequires: pkgconfig(gpg-error)
BuildRequires: pkgconfig(gpgme)
BuildRequires: pkgconfig(openssl)
BuildRequires: pkgconfig(liblzma)
BuildRequires: pkgconfig(libselinux)
BuildRequires: pkgconfig(mount)
BuildRequires: pkgconfig(avahi-client)
BuildRequires: pkgconfig(libsystemd)
BuildRequires: pkgconfig(fuse3)
BuildRequires: pkgconfig(libsodium)
BuildRequires: pkgconfig(ext2fs)
BuildRequires: kernel-headers
BuildRequires: libxslt
BuildRequires: docbook-style-xsl
BuildRequires: gnupg2
BuildRequires: attr
BuildRequires: python3

%description
OSTree is a tool for managing bootable, immutable, versioned filesystem trees.

%package devel
Summary: Development files for %{name}
Requires: %{name}%{?_isa} = %{version}-%{release}
%description devel
%{summary}.

%prep
%oreon_sha256
%autosetup -n libostree-%{version} -p1

%build
%configure \
  --disable-static \
  --with-builtin-grub2-mkconfig \
  --with-crypto=openssl \
  --with-openssl \
  --with-curl \
  --with-soup3 \
  --with-selinux \
  --with-libmount \
  --with-avahi \
  --with-libsystemd \
  --with-ed25519-libsodium \
  --enable-gtk-doc \
  --enable-man
%make_build

%install
%make_install
find %{buildroot} -name '*.la' -delete -print
%find_lang ostree --all-name

%check
%if %{with check}
make check
%endif

%ldconfig_scriptlets

%files -f ostree.lang
%license COPYING
%doc README.md
%{_bindir}/ostree
%{_bindir}/rofiles-fuse
%{_libexecdir}/libostree/
%{_libdir}/libostree-1.so.1*
%{_libdir}/girepository-1.0/OSTree-1.0.typelib
%{_unitdir}/*
%{_prefix}/lib/systemd/system-generators/*
%{_datadir}/ostree/
%{_datadir}/dbus-1/system-services/*
%{_datadir}/dbus-1/system.d/*
%{_mandir}/man1/ostree*
%{_mandir}/man5/ostree*
%{_sysconfdir}/ostree/

%files devel
%{_includedir}/ostree-1/
%{_libdir}/libostree-1.so
%{_libdir}/pkgconfig/ostree-1.pc
%{_datadir}/gir-1.0/OSTree-1.0.gir
%{_datadir}/gtk-doc/html/ostree/

%changelog
%autochangelog
