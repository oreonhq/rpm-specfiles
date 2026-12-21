# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 2640fc56a795f29d28ef15e13c34a47e223960b0240e8cb0a82d9b0738695333

Name: lua5.1
Version: 5.1.5
Release: 1%{?dist}
Summary: Lightweight programming language, version 5.1
License: MIT
URL: https://www.lua.org
Source0: https://www.lua.org/ftp/lua-%{version}.tar.gz
Patch0: xxx-free-mycflags.patch

BuildRequires: oreon-rpm-macros
BuildRequires: make
BuildRequires: gcc
BuildRequires: pkgconfig
BuildRequires: pkgconfig(ncurses)
BuildRequires: pkgconfig(readline)

%description
Lua 5.1 is installed in parallel with later Lua versions.

%package devel
Summary: Development files for %{name}
Requires: %{name}%{?_isa} = %{version}-%{release}
%description devel
%{summary}.

%prep
%oreon_sha256
%autosetup -n lua-%{version} -p1

%build
%make_build CC="%{__cc}" MYCFLAGS="%{optflags} -fPIC -DLUA_USE_LINUX" MYLDFLAGS="%{build_ldflags}" linux
cd src
%{__cc} %{optflags} %{build_ldflags} -shared -Wl,-soname,liblua5.1.so.5.1 \
  -o liblua5.1.so.%{version} \
  lapi.o lcode.o ldebug.o ldo.o ldump.o lfunc.o lgc.o llex.o lmem.o \
  lobject.o lopcodes.o lparser.o lstate.o lstring.o ltable.o ltm.o \
  lundump.o lvm.o lzio.o lauxlib.o lbaselib.o ldblib.o liolib.o \
  lmathlib.o loslib.o ltablib.o lstrlib.o loadlib.o linit.o \
  -lm -ldl

%install
%make_install INSTALL_TOP=%{buildroot}%{_prefix} \
  INSTALL_BIN=%{buildroot}%{_bindir} \
  INSTALL_INC=%{buildroot}%{_includedir}/lua5.1 \
  INSTALL_LIB=%{buildroot}%{_libdir} \
  INSTALL_MAN=%{buildroot}%{_mandir}/man1 \
  TO_BIN="lua luac" \
  TO_LIB="liblua.a"
rm -f %{buildroot}%{_libdir}/liblua.a
mv %{buildroot}%{_bindir}/lua %{buildroot}%{_bindir}/lua5.1
mv %{buildroot}%{_bindir}/luac %{buildroot}%{_bindir}/luac5.1
mv %{buildroot}%{_mandir}/man1/lua.1 %{buildroot}%{_mandir}/man1/lua5.1.1
mv %{buildroot}%{_mandir}/man1/luac.1 %{buildroot}%{_mandir}/man1/luac5.1.1
install -Dpm0755 src/liblua5.1.so.%{version} %{buildroot}%{_libdir}/liblua5.1.so.%{version}
ln -s liblua5.1.so.%{version} %{buildroot}%{_libdir}/liblua5.1.so.5.1
ln -s liblua5.1.so.5.1 %{buildroot}%{_libdir}/liblua5.1.so
install -dpm0755 %{buildroot}%{_libdir}/pkgconfig
cat > %{buildroot}%{_libdir}/pkgconfig/lua5.1.pc << EOF
prefix=%{_prefix}
exec_prefix=%{_prefix}
libdir=%{_libdir}
includedir=%{_includedir}/lua5.1
Name: Lua
Description: Lua 5.1 language library
Version: %{version}
Libs: -L\${libdir} -llua5.1 -lm -ldl
Cflags: -I\${includedir}
EOF

%ldconfig_scriptlets

%files
%license COPYRIGHT
%doc README
%{_bindir}/lua5.1
%{_bindir}/luac5.1
%{_libdir}/liblua5.1.so.5.1*
%{_mandir}/man1/lua5.1.1*
%{_mandir}/man1/luac5.1.1*

%files devel
%{_includedir}/lua5.1/
%{_libdir}/liblua5.1.so
%{_libdir}/pkgconfig/lua5.1.pc

%changelog
%autochangelog
