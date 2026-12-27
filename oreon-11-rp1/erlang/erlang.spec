# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 26357f815647ff49e129e8cda94f7822a95f69b3d58a5f464e0d3d271a026d32

%bcond doc 0
%bcond fips 1
%bcond java 0
%bcond wx 0

%global __with_emacs 1
%global __with_examples 1
%global __with_java %{with java}
%global jinterface_ver 1.14.1
%global __with_wxwidgets %{with wx}
%global _lto_cflags %{nil}

Name:		erlang
Version:	29.2.1
Release:	1%{?dist}
Summary:	General-purpose programming language and runtime environment

License:	Apache-2.0
URL:		https://www.erlang.org
VCS:		git:https://github.com/erlang/otp.git
Source0:	https://github.com/erlang/otp/archive/OTP-%{version}/otp-OTP-%{version}.tar.gz
Source5:	epmd.service
Source6:	epmd.socket
Source7:	epmd@.service
Source8:	epmd@.socket
# The Requires of the subpackages on each other, generated from the calls
# of their BEAM files
Source998:	otp-find-requires.py
BuildRequires:	python3
%global _local_file_attrs otp
%global __otp_requires %{__python3} %{SOURCE998} %{_libdir}/erlang/lib %{name} %{version}-%{release} %{?_isa}
%global __otp_path ^%{_libdir}/erlang/lib/[^/]+/ebin/[^/]+\\.beam$
%global __otp_protocol multifile
Patch1: otp-0001-Do-not-format-man-pages-and-do-not-install-miscellan.patch
Patch2: otp-0002-Remove-rpath.patch
Patch3: otp-0003-Do-not-install-C-sources.patch
Patch4: otp-0004-Do-not-install-Java-sources.patch
Patch5: otp-0005-Do-not-install-nteventlog-and-related-doc-files-on-n.patch
Patch6: otp-0006-Add-extra-search-directory.patch
Patch8: otp-0008-Load-man-pages-from-system-wide-directory.patch
Patch9: otp-0009-Add-GDB-tools.patch

BuildRequires:	oreon-rpm-macros
BuildRequires:	gcc
BuildRequires:	gcc-c++
# For gdb-tools
BuildRequires:	gdb
BuildRequires:	flex
BuildRequires:	make

%if %{with doc}
BuildRequires:	erlang
%endif

# for <systemd/sd-daemon.h>
BuildRequires:	systemd-devel
BuildRequires:	systemd
%{?systemd_requires}
Requires:	systemd
BuildRequires:	autoconf
BuildRequires:	automake

Requires: %{name}-asn1%{?_isa} = %{version}-%{release}
%if %{__with_wxwidgets}
Requires: %{name}-common_test%{?_isa} = %{version}-%{release}
%endif
Requires: %{name}-compiler%{?_isa} = %{version}-%{release}
Requires: %{name}-crypto%{?_isa} = %{version}-%{release}
%if %{__with_wxwidgets}
Requires: %{name}-debugger%{?_isa} = %{version}-%{release}
%endif
Requires: %{name}-dialyzer%{?_isa} = %{version}-%{release}
Requires: %{name}-diameter%{?_isa} = %{version}-%{release}
Requires: %{name}-edoc%{?_isa} = %{version}-%{release}
Requires: %{name}-eldap%{?_isa} = %{version}-%{release}
Requires: %{name}-erl_interface%{?_isa} = %{version}-%{release}
Requires: %{name}-erts%{?_isa} = %{version}-%{release}
%if %{__with_wxwidgets}
Requires: %{name}-et%{?_isa} = %{version}-%{release}
%endif
Requires: %{name}-eunit%{?_isa} = %{version}-%{release}
Requires: %{name}-ftp%{?_isa} = %{version}-%{release}
Requires: %{name}-inets%{?_isa} = %{version}-%{release}
%if %{__with_java}
Requires: %{name}-jinterface%{?_isa} = %{version}-%{release}
%endif
Requires: %{name}-kernel%{?_isa} = %{version}-%{release}
%if %{__with_wxwidgets}
Requires: %{name}-megaco%{?_isa} = %{version}-%{release}
%endif
Requires: %{name}-mnesia%{?_isa} = %{version}-%{release}
%if %{__with_wxwidgets}
Requires: %{name}-observer%{?_isa} = %{version}-%{release}
%endif
Requires: %{name}-odbc%{?_isa} = %{version}-%{release}
Requires: %{name}-os_mon%{?_isa} = %{version}-%{release}
Requires: %{name}-parsetools%{?_isa} = %{version}-%{release}
Requires: %{name}-public_key%{?_isa} = %{version}-%{release}
%if %{__with_wxwidgets}
Requires: %{name}-reltool%{?_isa} = %{version}-%{release}
%endif
Requires: %{name}-runtime_tools%{?_isa} = %{version}-%{release}
Requires: %{name}-sasl%{?_isa} = %{version}-%{release}
Requires: %{name}-snmp%{?_isa} = %{version}-%{release}
Requires: %{name}-ssh%{?_isa} = %{version}-%{release}
Requires: %{name}-ssl%{?_isa} = %{version}-%{release}
Requires: %{name}-stdlib%{?_isa} = %{version}-%{release}
Requires: %{name}-syntax_tools%{?_isa} = %{version}-%{release}
Requires: %{name}-tftp%{?_isa} = %{version}-%{release}
Requires: %{name}-tools%{?_isa} = %{version}-%{release}
%if %{__with_wxwidgets}
Requires: %{name}-wx%{?_isa} = %{version}-%{release}
%endif
Requires: %{name}-xmerl%{?_isa} = %{version}-%{release}

%description
Erlang is a general-purpose programming language and runtime
environment. Erlang has built-in support for concurrency, distribution
and fault tolerance. Erlang is used in several large telecommunication
systems from Ericsson.


%package asn1
Summary: Provides support for Abstract Syntax Notation One

%description asn1
Provides support for Abstract Syntax Notation One.

%if %{__with_wxwidgets}
%package common_test
Summary: A portable framework for automatic testing

%description common_test
A portable framework for automatic testing.
%endif

%package compiler
Summary: A byte code compiler for Erlang which produces highly compact code

%description compiler
A byte code compiler for Erlang which produces highly compact code.

%package crypto
Summary: Cryptographical support
BuildRequires: pkgconfig(openssl)

%description crypto
Cryptographical support.

%if %{__with_wxwidgets}
%package debugger
Summary: A debugger for debugging and testing of Erlang programs

%description debugger
A debugger for debugging and testing of Erlang programs.
%endif

%package dialyzer
Summary: A DIscrepancy AnaLYZer for ERlang programs
Recommends: graphviz

%description dialyzer
A DIscrepancy AnaLYZer for ERlang programs.

%package diameter
Summary: Diameter (RFC 3588) library
BuildRequires: ed

%description diameter
Diameter (RFC 3588) library

%if %{with doc}
%package doc
Summary: Erlang documentation

%description doc
Documentation for Erlang.
%endif

%package edoc
Summary: A utility used to generate documentation out of tags in source files

%description edoc
A utility used to generate documentation out of tags in source files.

%package eldap
Summary: Erlang LDAP library

%description eldap
Erlang LDAP library.

%package erl_interface
Summary: Low level interface to C
Requires: %{name}-erts%{?_isa} = %{version}-%{release}

%description erl_interface
Low level interface to C.

%package erts
Summary: Functionality necessary to run the Erlang System itself
BuildRequires: lksctp-tools-devel
BuildRequires: m4
BuildRequires: ncurses-devel
BuildRequires: zlib-devel
# epmd user, epmd group
Requires: lksctp-tools
# See erts/emulator/beam/erl_driver.h or call erlang:system_info(driver_version).
Provides: erlang(erl_drv_version) = 3.3
# See erts/emulator/beam/erl_nif.h or call erlang:system_info(nif_version).
Provides: erlang(erl_nif_version) = 2.17
# git commit a465fe71ab3d0e224b2b4bd0fac69ae68ab9239d, see erts/emulator/asmjit.version
Provides: bundled(asmjit)
# Bundled parts of openssl in commit 609a562ff60e5456739dfd62bb395b9083a78cba
Provides: bundled(openssl) = 3.1.4
Provides: bundled(pcre) = 8.45
# Taken from https://github.com/ulfjack/ryu
Provides: bundled(ryu)

%description erts
Functionality necessary to run the Erlang System itself.

%if %{__with_wxwidgets}
%package et
Summary: An event tracer for Erlang programs

%description et
An event tracer for Erlang programs.
%endif

%package eunit
Summary: Support for unit testing

%description eunit
Support for unit testing.

%if %{__with_examples}
%package examples
Summary: Examples for some Erlang modules
Requires: %{name}-erts%{?_isa} = %{version}-%{release}
Requires: %{name}-kernel%{?_isa} = %{version}-%{release}
Requires: %{name}-public_key%{?_isa} = %{version}-%{release}
Requires: %{name}-sasl%{?_isa} = %{version}-%{release}
Requires: %{name}-ssl%{?_isa} = %{version}-%{release}
Requires: %{name}-stdlib%{?_isa} = %{version}-%{release}

%description examples
Examples for some Erlang modules.
%endif

%package ftp
Summary: FTP client

%description ftp
FTP client.

%package gdb-tools
Summary: GDB plugin
License: GPL-3.0-or-later
Requires: gdb

%description gdb-tools
GDB plugin.

%package inets
Summary: A set of services such as a Web server and a HTTP client etc

%description inets
A set of services such as a Web server and a HTTP client etc.

%if %{__with_java}
%package jinterface
Summary: A library for accessing Java from Erlang
BuildRequires: java-devel
BuildRequires: javapackages-common
BuildRequires: xmvn-tools
Requires: javapackages-filesystem
Requires: %{name}-erts%{?_isa} = %{version}-%{release}

%description jinterface
Low level interface to Java.
%endif

%package kernel
Summary: Main erlang library

%description kernel
Main erlang library.

%if %{__with_wxwidgets}
%package megaco
Summary: Megaco/H.248 support library

%description megaco
Megaco/H.248 is a protocol for control of elements in a physically
decomposed multimedia gateway, enabling separation of call control
from media conversion.
%endif

%package mnesia
Summary: A heavy duty real-time distributed database

%description mnesia
A heavy duty real-time distributed database.

%if %{__with_wxwidgets}
%package observer
Summary: A set of tools for tracing and investigation of distributed systems

%description observer
A set of tools for tracing and investigation of distributed systems.
%endif

%package odbc
Summary: A library for unixODBC support in Erlang
BuildRequires: unixODBC-devel

%description odbc
An interface to relational SQL-databases built on ODBC (Open Database
Connectivity).

%package os_mon
Summary: A monitor which allows inspection of the underlying operating system

%description os_mon
A monitor which allows inspection of the underlying operating system.

%package parsetools
Summary: A set of parsing and lexical analysis tools

%description parsetools
A set of parsing and lexical analysis tools.

%package public_key
Summary: API to public key infrastructure

%description public_key
API to public key infrastructure.

%if %{__with_wxwidgets}
%package reltool
Summary: A release management tool

%description reltool
Reltool is a release management tool. It analyses a given
Erlang/OTP installation and determines various dependencies
between applications. The graphical frontend depicts the
dependencies and enables interactive customization of a
target system. The backend provides a batch interface
for generation of customized target systems.
%endif

%package runtime_tools
Summary: A set of tools to include in a production system

%description runtime_tools
A set of tools to include in a production system.

%package sasl
Summary: The System Architecture Support Libraries

%description sasl
The System Architecture Support Libraries is a set of tools for
release upgrades and alarm handling etc.

%package snmp
Summary: Simple Network Management Protocol (SNMP) support

%description snmp
Simple Network Management Protocol (SNMP) support including a
MIB compiler and tools for creating SNMP agents.

%package ssh
Summary: Secure Shell application with sftp and ssh support

%description ssh
Secure Shell application with sftp and ssh support.

%package ssl
Summary: Secure Socket Layer support

%description ssl
Secure Socket Layer support.

%package stdlib
Summary: The Erlang standard libraries

%description stdlib
The Erlang standard libraries.

%package syntax_tools
Summary: A set of tools for dealing with erlang sources

%description syntax_tools
A utility used to handle abstract Erlang syntax trees,
reading source files differently, pretty-printing syntax trees.

%package tftp
Summary: TFTP client

%description tftp
TFTP client.

%package tools
Summary: A set of programming tools including a coverage analyzer etc
%if %{__with_emacs}
BuildRequires: emacs
BuildRequires: emacs-el
%endif
%if %{__with_emacs}
Requires: emacs-filesystem
%endif


%description tools
A set of programming tools including a coverage analyzer etc.

%if %{__with_wxwidgets}
%package wx
Summary: A library for wxWidgets support in Erlang
BuildRequires: wxGTK-devel
Requires: mesa-libGL
Requires: mesa-libGLU

%description wx
A Graphics System used to write platform independent user interfaces.
%endif

%package xmerl
Summary: Provides support for XML 1.0

%description xmerl
Provides support for XML 1.0.


%prep
%oreon_sha256

%autosetup -p1 -n otp-OTP-%{version}


# Create a sysusers.d config file
cat >erlang.sysusers.conf <<EOF
u epmd - 'Erlang Port Mapper Daemon' /dev/null -
EOF


%build
# Reconfigure everything to apply changes to the autotools templates
./otp_build autoconf

# Set up proper cflags/cxxflags first
%ifarch sparcv9 sparc64
ERL_FLAGS="${RPM_OPT_FLAGS} -mcpu=ultrasparc -fno-strict-aliasing"
%else
ERL_FLAGS="${RPM_OPT_FLAGS} -fno-strict-aliasing"
%endif

CFLAGS="${ERL_FLAGS}" CXXFLAGS="${ERL_FLAGS}" %configure --enable-shared-zlib --enable-sctp --enable-systemd --disable-silent-rules \
        %{?with_fips:--enable-fips} \
%if %{__with_java}
	\
%else
	--without-jinterface \
%endif
%if %{__with_wxwidgets}
	--with-wx-config=/usr/bin/wx-config
%else
	--without-common_test \
	--without-debugger \
	--without-et \
	--without-megaco \
	--without-observer \
	--without-reltool \
	--without-wx
%endif

# Remove pre-built BEAM files
make clean

%if %{__with_emacs}
# GNU Emacs/XEmacs related stuff
erlang_tools_vsn="$(sed -n 's/TOOLS_VSN = //p' lib/tools/vsn.mk)"

# GNU Emacs related stuff
cat > emacs-erlang-init.el << EOF
(setq load-path (cons "%{_emacs_sitelispdir}/erlang" load-path))
(setq erlang-root-dir "%{_libdir}/erlang")
(setq exec-path (cons "%{_libdir}/erlang/bin" exec-path))
(require 'erlang-start)
EOF
mkdir emacs-erlang
cp lib/tools/emacs/*.el emacs-erlang/
pushd emacs-erlang
%{_emacs_bytecompile} *.el
popd
%endif

%make_build

%if %{with doc}
# should use FOP_OPTS after #832323 is resolved
%ifnarch ppc %{power64}
export BASE_OPTIONS=-Xmx1024m
%else
export BASE_OPTIONS=-Xmx1536m
%endif
make docs
%endif


%install
%if %{__with_emacs}
# GNU Emacs/XEmacs related stuff
erlang_tools_vsn="$(sed -n 's/TOOLS_VSN = //p' lib/tools/vsn.mk)"

# GNU Emacs related stuff
install -m 0755 -d "$RPM_BUILD_ROOT%{_emacs_sitestartdir}"
install -m 0755 -d "$RPM_BUILD_ROOT%{_emacs_sitelispdir}/erlang"
install -m 0644 emacs-erlang-init.el "$RPM_BUILD_ROOT%{_emacs_sitestartdir}/erlang-init.el"
for f in lib/tools/emacs/{README,*.el}; do
	b="$(basename "$f")";
	ln -s "%{_libdir}/erlang/lib/tools-${erlang_tools_vsn}/emacs/$b" \
		"$RPM_BUILD_ROOT%{_emacs_sitelispdir}/erlang/"
done
install -m 0644 emacs-erlang/*.elc "$RPM_BUILD_ROOT%{_emacs_sitelispdir}/erlang/"
%endif

make DESTDIR=$RPM_BUILD_ROOT install

%if %{with doc}
env ERL_LIBS="$RPM_BUILD_ROOT%{_libdir}/erlang/lib" make DESTDIR=$RPM_BUILD_ROOT install-docs
%endif

# Do not install info files - they are almost empty and useless
find $RPM_BUILD_ROOT%{_libdir}/erlang -type f -name info -exec rm -f {} \;

%if %{__with_examples}
# fix 0775 permission on some directories
find $RPM_BUILD_ROOT%{_libdir}/erlang/lib/ssl-*/examples/ -type d -perm 0775 -print -exec chmod 755 {} \;
find $RPM_BUILD_ROOT%{_libdir}/erlang/lib/kernel-*/examples/uds_dist -type d -perm 0775 -print -exec chmod 755 {} \;
%else
# Remove all examples
find $RPM_BUILD_ROOT%{_libdir}/erlang/lib/ -mindepth 1 -maxdepth 2 -type d -name examples -exec rm -rf {} \;
%endif

chmod 0755 $RPM_BUILD_ROOT%{_libdir}/erlang/bin

# Relocate doc-files into the proper directory
%if %{with doc}
mkdir -p $RPM_BUILD_ROOT%{_docdir}/%{name}-%{version}/lib
pushd .
cd $RPM_BUILD_ROOT%{_libdir}/erlang
mv -v doc $RPM_BUILD_ROOT%{_docdir}/%{name}-%{version}
for i in erts-* ; do mv -v $i/doc $RPM_BUILD_ROOT%{_docdir}/%{name}-%{version}/$i ; done
cd $RPM_BUILD_ROOT%{_libdir}/erlang/lib
for i in * ; do
    if [ -d $i/doc ]; then
        mv -v $i/doc $RPM_BUILD_ROOT%{_docdir}/%{name}-%{version}/lib/$i
    fi
    # symlink 'chunks' in the code path for EEP-48 compliance (rhbz#2068758)
    if [ -d $RPM_BUILD_ROOT%{_docdir}/%{name}-%{version}/lib/$i/chunks ]; then
        mkdir $i/doc
        ln -s %{_docdir}/%{name}-%{version}/lib/$i/chunks $i/doc/
    fi
done
popd
cp -av AUTHORS LICENSE.txt README.md $RPM_BUILD_ROOT%{_docdir}/%{name}-%{version}
mv -v $RPM_BUILD_ROOT%{_libdir}/erlang/PR.template $RPM_BUILD_ROOT%{_docdir}/%{name}-%{version}
mv -v $RPM_BUILD_ROOT%{_libdir}/erlang/COPYRIGHT $RPM_BUILD_ROOT%{_docdir}/%{name}-%{version}
# We'll package it by marking it explicitly as doc - see below
rm -f $RPM_BUILD_ROOT%{_libdir}/erlang/README.md
%endif

# Win32-specific man-pages
rm -f $RPM_BUILD_ROOT%{_libdir}/erlang/man/man1/erlsrv.*
rm -f $RPM_BUILD_ROOT%{_libdir}/erlang/man/man1/werl.*
rm -f $RPM_BUILD_ROOT%{_libdir}/erlang/man/man3/win32reg.*

# remove empty directory
rm -r $RPM_BUILD_ROOT%{_libdir}/erlang/erts-*/man

%if %{with doc}
# Move man-pages to a system-wide directory - in the same way as Debian did
# Erlang files from man 3 have too generic names
for manpage in $RPM_BUILD_ROOT%{_libdir}/erlang/man/man3/*
do
	mv ${manpage} ${manpage}erl
done
mkdir -p $RPM_BUILD_ROOT%{_mandir}/
mv $RPM_BUILD_ROOT%{_libdir}/erlang/man/* $RPM_BUILD_ROOT%{_mandir}/
%endif

# remove outdated script
rm -f $RPM_BUILD_ROOT%{_libdir}/erlang/Install

# Replace identical executables with symlinks
for exe in $RPM_BUILD_ROOT%{_libdir}/erlang/erts-*/bin/*
do
	base="$(basename "$exe")"
	next="$RPM_BUILD_ROOT%{_libdir}/erlang/bin/${base}"
	rel="$(echo "$exe" | sed "s,^$RPM_BUILD_ROOT%{_libdir}/erlang/,../,")"
	if cmp "$exe" "$next"; then
		ln -sf "$rel" "$next"
	fi
done
for exe in $RPM_BUILD_ROOT%{_libdir}/erlang/bin/*
do
	base="$(basename "$exe")"
	next="$RPM_BUILD_ROOT%{_bindir}/${base}"
	rel="$(echo "$exe" | sed "s,^$RPM_BUILD_ROOT,,")"
	if cmp "$exe" "$next"; then
		ln -sf "$rel" "$next"
	fi
done

%if %{__with_java}
install -m 0755 -d "$RPM_BUILD_ROOT%{_javadir}/%{name}"

# erlang-jinterface
jinterface_lib_dir="$(ls -d1 $RPM_BUILD_ROOT%{_libdir}/erlang/lib/jinterface-*/ | sed "s,^$RPM_BUILD_ROOT,,")"
test -d "$RPM_BUILD_ROOT$jinterface_lib_dir"
mv -v "$RPM_BUILD_ROOT${jinterface_lib_dir}priv/OtpErlang.jar" "$RPM_BUILD_ROOT%{_javadir}/%{name}/"
# symlink *.jar files to appropriate places for subpackages
ln -s "%{_javadir}/%{name}/OtpErlang.jar" "$RPM_BUILD_ROOT${jinterface_lib_dir}priv/OtpErlang.jar"

sed 's;%%VSN%%;%{jinterface_ver};' lib/jinterface/java_src/pom.xml.src > lib/jinterface/pom.xml
%mvn_artifact lib/jinterface/pom.xml %{buildroot}%{_javadir}/%{name}/OtpErlang.jar
%mvn_file org.erlang.otp:jinterface erlang/OtpErlang
%mvn_install
%endif

# systemd-related stuff
install -D -p -m 0644 %{SOURCE5} %{buildroot}%{_unitdir}/epmd.service
install -D -p -m 0644 %{SOURCE6} %{buildroot}%{_unitdir}/epmd.socket
install -D -p -m 0644 %{SOURCE7} %{buildroot}%{_unitdir}/epmd@.service
install -D -p -m 0644 %{SOURCE8} %{buildroot}%{_unitdir}/epmd@.socket


mv %{buildroot}%{_bindir}/typer %{buildroot}%{_bindir}/erlang-typer
%if %{with doc}
mv %{buildroot}%{_mandir}/man1/typer.1 \
    %{buildroot}%{_mandir}/man1/erlang-typer.1
sed -r -i 's/^(\.TH[[:blank:]]+)?(typer)\b/\1erlang-\2/' \
    %{buildroot}%{_mandir}/man1/erlang-typer.1
%endif
%if !%{__with_wxwidgets}
for exe in ct_run
do
	rm -f $RPM_BUILD_ROOT/%{_bindir}/${exe}
	rm -f $RPM_BUILD_ROOT/%{_libdir}/erlang/bin/${exe}
	rm -f $RPM_BUILD_ROOT/%{_libdir}/erlang/erts-*/bin/${exe}
done
%endif

# Provide a place for noarch libs to live.
install -d -p -m 0755 %{buildroot}%{_datadir}/erlang/
install -d -p -m 0755 %{buildroot}%{_datadir}/erlang/lib

install -m0644 -D erlang.sysusers.conf %{buildroot}%{_sysusersdir}/erlang.conf

# GDB tools
install -D -p -m 0755 ./bin/*/jit-reader.so %{buildroot}%{_libdir}/gdb/jit-reader.so
erl_app_splits=""
for a in asn1 common_test compiler crypto debugger dialyzer diameter edoc eldap erl_interface et eunit ftp inets jinterface kernel megaco mnesia observer odbc os_mon parsetools public_key reltool runtime_tools sasl snmp ssh ssl stdlib syntax_tools tftp tools wx xmerl; do
  erl_app_splits="$erl_app_splits opt:$a:%{_libdir}/erlang/lib/${a}-*"
done
%oreon_autosplit \
  nodevel \
  opt:examples:%{_libdir}/erlang/lib/*/examples \
  opt:doc:%{_libdir}/erlang/lib/*/doc \
  opt:doc:%{_docdir}/%{name}-%{version}/doc \
  opt:doc:%{_docdir}/%{name}-%{version}/erts-* \
  opt:doc:%{_docdir}/%{name}-%{version}/lib \
  gdb-tools:%{_libdir}/gdb \
  opt:jinterface:%{_javadir} \
  opt:jinterface:%{_mavenpomdir} \
  opt:jinterface:%{_datadir}/maven-metadata \
  opt:common_test:%{_bindir}/ct_run \
  opt:common_test:%{_libdir}/erlang/bin/ct_run \
  dialyzer:%{_bindir}/dialyzer \
  dialyzer:%{_bindir}/erlang-typer \
  dialyzer:%{_libdir}/erlang/bin/dialyzer \
  dialyzer:%{_libdir}/erlang/bin/typer \
  erl_interface:%{_libdir}/erlang/bin/erl_call \
  opt:tools:%{_emacs_sitelispdir} \
  opt:tools:%{_emacs_sitestartdir} \
  $erl_app_splits \
  erts:%{_bindir} \
  erts:%{_libdir}/erlang \
  erts:%{_unitdir} \
  erts:%{_sysusersdir}

%check
TARGET="$(make target_configured)"
ERL_TOP="$(pwd)"
ERL_TOP=${ERL_TOP} make TARGET=${TARGET} release_tests
# Unfortunately running the tests will take several hours. So we build the
# package w/o tests for now. See this:
# https://github.com/erlang/otp/wiki/Running-tests




%oreon_files

%oreon_files asn1

%if %{__with_wxwidgets}
%oreon_files common_test
%endif

%oreon_files compiler

%oreon_files crypto

%if %{__with_wxwidgets}
%oreon_files debugger
%endif

%oreon_files dialyzer

%oreon_files diameter

%if %{with doc}
%oreon_files doc
%endif

%oreon_files edoc

%oreon_files eldap

%oreon_files erl_interface

%oreon_files erts
%dir %{_datadir}/erlang/
%dir %{_datadir}/erlang/lib/
%dir %{_libdir}/erlang/
%dir %{_libdir}/erlang/bin/
%dir %{_libdir}/erlang/lib/
%dir %{_libdir}/erlang/releases/

%if %{__with_wxwidgets}
%oreon_files et
%endif

%oreon_files eunit

%if %{__with_examples}
%oreon_files examples
%endif

%oreon_files ftp

%oreon_files gdb-tools

%oreon_files inets

%if %{__with_java}
%oreon_files jinterface
%endif

%oreon_files kernel

%if %{__with_wxwidgets}
%oreon_files megaco
%endif

%oreon_files mnesia

%if %{__with_wxwidgets}
%oreon_files observer
%endif

%oreon_files odbc

%oreon_files os_mon

%oreon_files parsetools

%oreon_files public_key

%if %{__with_wxwidgets}
%oreon_files reltool
%endif

%oreon_files runtime_tools

%oreon_files sasl

%oreon_files snmp

%oreon_files ssh

%oreon_files ssl

%oreon_files stdlib

%oreon_files syntax_tools

%oreon_files tftp

%oreon_files tools

%if %{__with_wxwidgets}
%oreon_files wx
%endif

%oreon_files xmerl


%changelog
%autochangelog
