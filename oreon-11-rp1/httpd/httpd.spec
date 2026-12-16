# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash da1f6afbe82a8f4425a0b1990c7faf1f8dc0432e12ed540680c6d9054ec37051
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           httpd
Version:        2.4.72
Release:        1%{?dist}
Summary:        High performance Unix-based HTTP server
License:        Apache-2.0
URL:            https://httpd.apache.org
Source0:        https://archive.apache.org/dist/httpd/httpd-%{version}.tar.bz2
Patch0:         fix-unknown-xmlChar-error.patch

BuildRequires:  oreon-rpm-macros
BuildRequires:  clang
BuildRequires:  autoconf
BuildRequires:  automake
BuildRequires:  libtool
BuildRequires:  make
BuildRequires:  perl-interpreter
BuildRequires:  apr-devel
BuildRequires:  apr-util-devel
BuildRequires:  brotli-devel
BuildRequires:  cyrus-sasl-devel
BuildRequires:  expat-devel
BuildRequires:  jansson-devel
BuildRequires:  libcurl-devel
BuildRequires:  libnghttp2-devel
BuildRequires:  libuuid-devel
BuildRequires:  libxml2-devel
BuildRequires:  lua-devel
BuildRequires:  openldap-devel
BuildRequires:  openssl-devel
BuildRequires:  pcre2-devel
BuildRequires:  zlib-devel

Provides:       webserver

%description
Apache HTTP Server is a powerful and flexible HTTP/1.1 compliant web server.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       apr-devel
Requires:       apr-util-devel

%description devel
Headers and the apxs tool for building modules for the Apache HTTP Server.

%prep
%oreon_sha256
%autosetup -p1 -n httpd-%{version}

%build
%oreon_configure \
    --sysconfdir=%{_sysconfdir}/httpd/conf \
    --libexecdir=%{_libdir}/httpd/modules \
    --datadir=%{_datadir}/httpd \
    --includedir=%{_includedir}/httpd \
    --localstatedir=%{_localstatedir} \
    --enable-so \
    --enable-suexec \
    --with-suexec-caller=apache \
    --with-suexec-docroot=/var/www \
    --with-suexec-logfile=/var/log/httpd/suexec.log \
    --with-suexec-bin=%{_sbindir}/suexec \
    --with-suexec-uidmin=99 \
    --with-suexec-gidmin=99 \
    --with-apr=%{_bindir}/apr-1-config \
    --with-apr-util=%{_bindir}/apu-1-config \
    --with-pcre=%{_prefix} \
    --enable-mods-shared=all \
    --enable-mpms-shared=all \
    --with-mpm=prefork \
    --enable-ssl \
    --with-ssl \
    --enable-proxy \
    --enable-cache \
    --enable-disk-cache \
    --enable-mem-cache \
    --enable-file-cache \
    --enable-ldap \
    --enable-authnz-ldap \
    --enable-cgid \
    --enable-cgi \
    --enable-authn-anon \
    --enable-authn-alias \
    --disable-imagemap \
    --enable-proxy-connect \
    --enable-proxy-http \
    --enable-proxy-ftp \
    --enable-deflate \
    --enable-dbd \
    --enable-exception-hook \
    --enable-dav \
    --enable-dav-fs \
    --enable-dav-lock
%oreon_make

%install
%oreon_make_install
rm -rf %{buildroot}%{_sysconfdir}/httpd/conf/original
rm -f %{buildroot}%{_sysconfdir}/httpd/conf/extra/httpd-vhosts.conf
mkdir -p %{buildroot}%{_localstatedir}/log/httpd
%oreon_autosplit

%oreon_files
%license LICENSE NOTICE
%doc ABOUT_APACHE CHANGES README

%oreon_files devel

%changelog
%autochangelog
