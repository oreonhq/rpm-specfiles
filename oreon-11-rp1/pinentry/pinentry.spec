# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash c2970f16d6afb66ecddfca767d743936c86239bff936eed7fd7597a678414b63

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           pinentry
Version:        1.3.3
Release:        1%{?dist}
Summary:        PIN or passphrase entry dialogs for GnuPG
License:        GPL-2.0-or-later
URL:            https://www.gnupg.org/related_software/pinentry/index.html
Source0:        https://gnupg.org/ftp/gcrypt/pinentry/pinentry-%{version}.tar.bz2

BuildRequires:  oreon-rpm-macros
BuildRequires:  autoconf
BuildRequires:  automake
BuildRequires:  libtool
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  gettext
BuildRequires:  pkgconf
BuildRequires:  pkgconfig(libassuan)
BuildRequires:  pkgconfig(gpg-error)
BuildRequires:  pkgconfig(ncursesw)
BuildRequires:  pkgconfig(libsecret-1)
BuildRequires:  pkgconfig(gcr-4)
BuildRequires:  pkgconfig(gtk4)
BuildRequires:  cmake(Qt6Core)
BuildRequires:  cmake(Qt6Widgets)
BuildRequires:  qt6-qtbase-devel
BuildRequires:  make

%description
pinentry is a collection of dialog programs that allow GnuPG to read
passphrases and PIN numbers in a secure manner. This package includes the
tty, curses, Qt, and GNOME 3 frontends, with libsecret support.

%prep
%oreon_sha256
%autosetup -p1

%build
%configure \
  --enable-pinentry-tty \
  --enable-pinentry-curses \
  --enable-pinentry-gnome3 \
  --enable-pinentry-qt \
  --enable-fallback-curses \
  --enable-libsecret \
  --enable-ncurses \
  --disable-pinentry-gtk2 \
  --disable-pinentry-qt5 \
  --disable-pinentry-fltk \
  --disable-pinentry-emacs \
  --disable-pinentry-efl \
  --disable-inside-emacs
%make_build

%install
%make_install

%files
%license COPYING
%doc AUTHORS NEWS README
%{_bindir}/pinentry
%{_bindir}/pinentry-tty
%{_bindir}/pinentry-curses
%{_bindir}/pinentry-gnome3
%{_bindir}/pinentry-qt
%{_datadir}/applications/org.gnupg.pinentry-qt.desktop
%{_datadir}/pixmaps/pinentry.png
%{_infodir}/pinentry.info*

%changelog
%autochangelog
