# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 61e185393176852f03b901b3b05b19fbc5ad8258ff142f3da6e70b1b83513326
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

%bcond_without tests

Name:           transfig
Version:        3.2.9a
Release:        1%{?dist}
Epoch:          1
Summary:        Utility for converting FIG files (made by xfig) to other formats
License:        Xfig
URL:            https://sourceforge.net/projects/mcj/
Source0:        https://downloads.sourceforge.net/project/mcj/fig2dev-%{version}.tar.xz

Patch:          0001-Avoid-integer-overflow.patch
Patch:          0002-Fix-invalid-value-passed-to-strchr.patch
Patch:          fig2dev-3.2.9a-prototypes.patch

Requires:       ghostscript
Requires:       bc
Requires:       netpbm-progs

BuildRequires: oreon-rpm-macros
BuildRequires: autoconf
BuildRequires: automake
BuildRequires: clang
BuildRequires: gcc
BuildRequires:  make
BuildRequires:  libtool
BuildRequires:  libpng-devel
BuildRequires:  libjpeg-devel
BuildRequires:  libXpm-devel
BuildRequires:  ghostscript

%if !%{with bootstrap}
%if %{with tests}
BuildRequires:  GraphicsMagick
BuildRequires:  ImageMagick
BuildRequires:  netpbm-progs
%endif
%endif

%description
The transfig utility creates a makefile which translates FIG (created by xfig)
or PIC figures into a specified LaTeX graphics language (for example,
PostScript(TM)). Transfig is used to create TeX documents which are portable
(i.e., they can be printed in a wide variety of environments).

Install transfig if you need a utility for translating FIG or PIC figures into
certain graphics languages.

%prep
%oreon_sha256
%autosetup -p1 -n fig2dev-%{version}
autoreconf -i

iconv -f ISO-8859-15 -t UTF-8 man/fig2dev.1.in -o fig2dev.1.in.new
touch -r man/fig2dev.1.in fig2dev.1.in.new
mv fig2dev.1.in.new man/fig2dev.1.in

%build
%configure --enable-transfig
%make_build

%install
%make_install

%if %{with tests} && !%{with bootstrap}
%check
%make_build check
%endif

%files
%doc CHANGES transfig/doc/manual.pdf
%{_bindir}/transfig
%{_bindir}/fig2dev
%{_bindir}/fig2ps2tex
%{_bindir}/pic2tpic
%{_datadir}/fig2dev/i18n/*.ps
%{_mandir}/man1/*.1.gz

%changelog
%autochangelog
