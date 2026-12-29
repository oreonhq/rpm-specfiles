# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash c2970f16d6afb66ecddfca767d743936c86239bff936eed7fd7597a678414b63

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           pinentry
Version:        1.3.3
Release:        2%{?dist}
Summary:        PIN or passphrase entry dialogs for GnuPG
License:        GPL-2.0-or-later
URL:            https://www.gnupg.org/related_software/pinentry/index.html
Source0:        https://gnupg.org/ftp/gcrypt/pinentry/pinentry-%{version}.tar.bz2
Source1:        pinentry-wrapper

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
%if %{without bootstrap}
BuildRequires:  pkgconfig(gcr-4)
BuildRequires:  pkgconfig(gtk4)
BuildRequires:  cmake(Qt6Core)
BuildRequires:  cmake(Qt6Widgets)
BuildRequires:  qt6-qtbase-devel
%endif
BuildRequires:  make
Provides:       %{name}-curses = %{version}-%{release}

%description
pinentry is a collection of dialog programs that allow GnuPG to read
passphrases and PIN numbers in a secure manner. This package includes the
curses frontend, with libsecret support.

%package tty
Summary:        TTY frontend for pinentry
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description tty
This package contains the tty frontend for pinentry.

%if %{without bootstrap}
%package gnome3
Summary:        GNOME 3 frontend for pinentry
Requires:       %{name}%{?_isa} = %{version}-%{release}
Provides:       %{name}-gui = %{version}-%{release}

%description gnome3
This package contains the GNOME 3 frontend for pinentry.

%package qt
Summary:        Qt frontend for pinentry
Requires:       %{name}%{?_isa} = %{version}-%{release}
Provides:       %{name}-gui = %{version}-%{release}
Provides:       %{name}-qt6 = %{version}-%{release}

%description qt
This package contains the Qt frontend for pinentry.
%endif

%prep
%oreon_sha256
%autosetup -p1

%build
%configure \
  --enable-pinentry-tty \
  --enable-pinentry-curses \
%if %{without bootstrap}
  --enable-pinentry-gnome3 \
  --enable-pinentry-qt \
%else
  --disable-pinentry-gnome3 \
  --disable-pinentry-qt \
%endif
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
rm -f %{buildroot}%{_bindir}/pinentry
install -p -m 755 %{SOURCE1} %{buildroot}%{_bindir}/pinentry
%oreon_autosplit \
%if %{without bootstrap}
  gnome3:%{_bindir}/pinentry-gnome3 \
  qt:%{_bindir}/pinentry-qt \
  qt:%{_datadir}/applications/org.gnupg.pinentry-qt.desktop \
  qt:%{_datadir}/pixmaps/pinentry.png \
%endif
  tty:%{_bindir}/pinentry-tty

%oreon_files
%license COPYING
%doc AUTHORS NEWS README

%oreon_files tty

%if %{without bootstrap}
%oreon_files gnome3

%oreon_files qt
%endif

%changelog
%autochangelog
