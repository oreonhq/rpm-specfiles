# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 772ce7a97c07c2db4c957c93af7ab4dff4bd3037772836b6afbcd0974023b3d6
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap


Summary:        GUI toolkit for Tcl
Name:           tk
Version:        9.1.0
%global major %(echo %{version} | cut -d. -f1-2)
Release:        1%{?dist}
License:        TCL
URL:            https://www.tcl-lang.org/
Source0:        https://downloads.sourceforge.net/tcl/%{name}%{version}-src.tar.gz
Source1:        icons.tcl

BuildRequires:  oreon-rpm-macros
BuildRequires:  automake
BuildRequires:  libtool
BuildRequires:  make
BuildRequires:  autoconf
BuildRequires:  m4
BuildRequires:  tcl-devel >= %(echo %{version} | cut -d. -f1-3)
BuildRequires:  pkgconfig(x11)
BuildRequires:  pkgconfig(xft)
BuildRequires:  pkgconfig(fontconfig)
BuildRequires:  pkgconfig(xscrnsaver)
BuildRequires:  chrpath
Provides:       %{_bindir}/wish

%description
Tk is a X Windows widget set designed to work closely with the tcl
scripting language. It allows you to write simple programs with full
featured GUIs in only a little more time then it takes to write a
text based interface. Tcl/Tk applications can also be run on Windows
and Macintosh platforms.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       pkgconfig(x11)
Provides:       %{name}-devel = %{version}-%{release}

%description devel
This package contains development files for %{name}.

%prep
%oreon_sha256
%autosetup -p1 -n tk%{version}

cp -f %{SOURCE1} library

%build
pushd unix
autoconf
%configure \
    --enable-threads \
%ifnarch %{ix86}
    --enable-64bit \
%endif
    --disable-rpath \
    --disable-zipfs

%make_build CFLAGS="%{optflags}" TK_LIBRARY="%{_datadir}/%{name}%{major}"
popd

%install
make install -C unix INSTALL_ROOT=%{buildroot} TK_LIBRARY=%{_datadir}/%{name}%{major}

ln -s wish%{major} %{buildroot}%{_bindir}/wish

ln -s libtcl9%{name}%{major}.so %{buildroot}%{_libdir}/lib%{name}.so

mkdir -p %{buildroot}/%{_includedir}/%{name}-private/{generic/ttk,unix}
find generic unix -name "*.h" -exec cp -p '{}' %{buildroot}/%{_includedir}/%{name}-private/'{}' ';'
( cd %{buildroot}/%{_includedir}
  for i in *.h ; do
    [ -f %{buildroot}/%{_includedir}/%{name}-private/generic/$i ] && ln -sf ../../$i %{buildroot}/%{_includedir}/%{name}-private/generic ;
  done
)

sed -i -e "s|$PWD/unix|%{_libdir}|; s|$PWD|%{_includedir}/%{name}-private|" %{buildroot}/%{_libdir}/%{name}Config.sh

%ldconfig_scriptlets

%files
%license license.terms
%{_bindir}/wish*
%{_datadir}/tk%{major}
%{_libdir}/%{name}%{major}
%{_libdir}/lib*%{major}.so
%{_mandir}/man1/*
%{_mandir}/mann/*

%files devel
%{_includedir}/*.h
%dir %{_includedir}/tk-private
%{_includedir}/tk-private/*
%{_libdir}/tkConfig.sh
%{_libdir}/libtk.so
%{_libdir}/*.a
%{_libdir}/pkgconfig/tk.pc
%{_mandir}/man3/*

%changelog
%autochangelog
