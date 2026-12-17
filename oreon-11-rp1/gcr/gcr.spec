# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash c4442c15d4330f17a1f5194df08c576877af68412ab2521446a93bd5e24c931b

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

%bcond_with check

Name:           gcr
Version:        4.4.1
Release:        1%{?dist}
Summary:        Libraries for displaying certificates and accessing key stores
License:        LGPL-2.0-or-later
URL:            https://gitlab.gnome.org/GNOME/gcr
Source0:        https://download.gnome.org/sources/gcr/4.4/gcr-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  meson
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc
BuildRequires:  pkgconf
BuildRequires:  gettext
BuildRequires:  gi-docgen
BuildRequires:  vala
BuildRequires:  gnupg2
BuildRequires:  openssh
BuildRequires:  pkgconfig(glib-2.0)
BuildRequires:  pkgconfig(gobject-introspection-1.0)
BuildRequires:  pkgconfig(gtk4)
BuildRequires:  pkgconfig(libgcrypt)
BuildRequires:  pkgconfig(libsecret-1)
BuildRequires:  pkgconfig(p11-kit-1)
BuildRequires:  pkgconfig(libsystemd)
BuildRequires:  pkgconfig(systemd)
BuildRequires: openssh-clients

%description
GCR is a library for displaying certificates and crypto UI and for accessing
key stores. GCK is a library for accessing PKCS#11 modules such as smart
cards in a GObject oriented way.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Provides:       pkgconfig(gcr-4) = %{version}
Provides:       pkgconfig(gck-2) = %{version}

%description devel
Headers, pkg-config, typelib, and VAPI files for gcr and gck.

%prep
%oreon_sha256
%autosetup -p1

%build
%meson \
  -Dintrospection=true \
  -Dvapi=true \
  -Dgtk4=true \
  -Dgtk_doc=true \
  -Dssh_agent=true \
  -Dsystemd=enabled \
  -Dcrypto=libgcrypt \
  -Dgpg_path=%{_bindir}/gpg
%meson_build

%install
%meson_install
%find_lang gcr-4 --all-name

%check
%if %{with check}
%meson_test
%endif

%ldconfig_scriptlets

%files -f gcr-4.lang
%license COPYING
%doc README.md NEWS
%{_bindir}/gcr-viewer-gtk4
%{_libexecdir}/gcr-ssh-agent
%{_libexecdir}/gcr4-ssh-askpass
%{_libdir}/libgcr-4.so.4*
%{_libdir}/libgck-2.so.2*
%{_libdir}/girepository-1.0/Gck-2.typelib
%{_libdir}/girepository-1.0/Gcr-4.typelib
%{_userunitdir}/gcr-ssh-agent.service
%{_userunitdir}/gcr-ssh-agent.socket

%files devel
%{_includedir}/gcr-4/
%{_includedir}/gck-2/
%{_libdir}/libgcr-4.so
%{_libdir}/libgck-2.so
%{_libdir}/pkgconfig/gcr-4.pc
%{_libdir}/pkgconfig/gck-2.pc
%{_datadir}/gir-1.0/Gck-2.gir
%{_datadir}/gir-1.0/Gcr-4.gir
%{_datadir}/vala/vapi/gcr-4.vapi
%{_datadir}/vala/vapi/gcr-4.deps
%{_datadir}/vala/vapi/gck-2.vapi
%{_datadir}/vala/vapi/gck-2.deps
%{_datadir}/doc/gcr-4/
%{_datadir}/doc/gck-2/

%changelog
%autochangelog
