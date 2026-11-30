# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 77a5cb437c45d1115f3b593802c20651d8c93803ed1073278dc1a1240016f10d

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           aspell-en
Version:        2026.02.25
Release:        1%{?dist}
Summary:        English dictionary for aspell
License:        LicenseRef-aspell-en
URL:            http://aspell.net
Source0:        https://ftp.gnu.org/gnu/aspell/dict/en/aspell6-en-%{version}-0.tar.bz2

BuildRequires:  oreon-rpm-macros
BuildRequires:  aspell
BuildRequires:  make
Requires:       aspell

%description
The English word list and dictionaries used by the aspell spell checker.

%prep
%oreon_sha256
%autosetup -n aspell6-en-%{version}-0 -p1

%build
./configure
%make_build

%install
%make_install

%files
%license Copyright
%{_libdir}/aspell-0.60/*.rws
%{_libdir}/aspell-0.60/*.multi
%{_libdir}/aspell-0.60/*.alias
%{_datadir}/aspell/en.dat
%{_datadir}/aspell/en_phonet.dat
%{_datadir}/aspell/en_affix.dat

%changelog
%autochangelog
