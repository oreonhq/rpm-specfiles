# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 2b76e6da1506346c54b36ba1a3aeedcd28f4cb7d6a8793d217f209456c92dd4c
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: gnome-text-editor
Version: 51.0
Release: 1%{?dist}
Summary: Simple text editor for the GNOME desktop
License: GPL-3.0-or-later
URL: https://apps.gnome.org/TextEditor/
Source0: https://download.gnome.org/sources/gnome-text-editor/51/gnome-text-editor-%{version}.tar.xz

Requires: enchant
Requires: libspelling
Requires: gtksourceview5

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: patchelf
BuildRequires: pkgconfig(editorconfig)
BuildRequires: pkgconfig(enchant-2)
BuildRequires: pkgconfig(gio-unix-2.0)
BuildRequires: pkgconfig(gtk4)
BuildRequires: pkgconfig(gtksourceview-5)
BuildRequires: pkgconfig(icu-uc)
BuildRequires: pkgconfig(libadwaita-1)
BuildRequires: pkgconfig(libspelling-1)
BuildRequires: desktop-file-utils
BuildRequires: gettext
BuildRequires: itstool
%endif

%description
GNOME Text Editor is a simple text editor that focuses on session management.
It works hard to keep track of changes and state even if you quit the application.
You can come back to your work even if you've never saved it to a file.

%prep
%oreon_sha256
%autosetup -p1

%build
%oreon_meson -Ddevelopment=false
%oreon_meson_build

%install
%oreon_meson_install
find %{buildroot} -type f | while read -r f; do
  file -b "$f" | grep -q '^ELF' || continue
  r=$(patchelf --print-rpath "$f")
  if [ -n "$r" ]; then
    chmod u+w "$f"
    patchelf --remove-rpath "$f"
  fi
done
%oreon_filelist

%files -f %{_builddir}/%{name}.files
%license COPYING
%doc README.md NEWS
