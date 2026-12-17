# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash a822afacfc3a36196dbf7fa567f8d366114779564146903fceef0805b5147a14

%bcond_with check
Name: flatpak
Version: 1.18.6
Release: 1%{?dist}
Summary: Application sandboxing and distribution framework
License: LGPL-2.1-or-later
URL: https://flatpak.org
Source0: https://github.com/flatpak/flatpak/releases/download/%{version}/flatpak-%{version}.tar.xz

BuildRequires: oreon-rpm-macros
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: gcc
BuildRequires: pkgconfig
BuildRequires: gettext
BuildRequires: gtk-doc
BuildRequires: gobject-introspection
BuildRequires: xmlto
BuildRequires: python3
BuildRequires: pkgconfig(gio-unix-2.0)
BuildRequires: pkgconfig(ostree-1)
BuildRequires: pkgconfig(json-glib-1.0)
BuildRequires: pkgconfig(libarchive)
BuildRequires: pkgconfig(libxml-2.0)
BuildRequires: pkgconfig(libzstd)
BuildRequires: pkgconfig(libseccomp)
BuildRequires: pkgconfig(libcap)
BuildRequires: pkgconfig(libsoup-3.0)
BuildRequires: pkgconfig(gpgme)
BuildRequires: pkgconfig(polkit-gobject-1)
BuildRequires: pkgconfig(libcurl)
BuildRequires: pkgconfig(xau)
BuildRequires: pkgconfig(dconf)
BuildRequires: pkgconfig(libsystemd)
BuildRequires: pkgconfig(fuse3)
BuildRequires: pkgconfig(wayland-client)
BuildRequires: pkgconfig(wayland-protocols)
BuildRequires: pkgconfig(appstream)
BuildRequires: bubblewrap
BuildRequires: xdg-dbus-proxy
BuildRequires: bison
BuildRequires: python3-pyparsing
BuildRequires: libxslt
BuildRequires: docbook-style-xsl
BuildRequires: pkgconfig(gdk-pixbuf-2.0)
BuildRequires: pkgconfig(polkit-agent-1)
BuildRequires: pkgconfig(wayland-scanner)
Requires: bubblewrap
Requires: xdg-dbus-proxy
Requires: ostree
Requires: fuse3
%{?sysusers_requires_compat}

%description
Flatpak is a system for building, distributing, and running sandboxed
desktop applications.

%package devel
Summary: Development files for %{name}
Requires: %{name}%{?_isa} = %{version}-%{release}
%description devel
%{summary}.

%package session-helper
Summary: Session helper for %{name}
Requires: %{name}%{?_isa} = %{version}-%{release}
%description session-helper
%{summary}.

%prep
%oreon_sha256
%autosetup -n flatpak-%{version} -p1

%build
%meson \
  -Dsystem_bubblewrap=%{_bindir}/bwrap \
  -Dsystem_dbus_proxy=%{_bindir}/xdg-dbus-proxy \
  -Dsysusersdir=%{_sysusersdir} \
  -Dtmpfilesdir=%{_tmpfilesdir} \
  -Dsystemdsystemunitdir=%{_unitdir} \
  -Dsystemduserunitdir=%{_userunitdir} \
  -Dauto_sideloading=true \
  -Dsystemd=enabled \
  -Dtests=false \
  -Dmalcontent=disabled \
  -Dselinux_module=disabled \
  -Dgtkdoc=enabled \
  -Dgir=enabled \
  -Dman=enabled \
  -Ddocbook_docs=enabled \
  -Dseccomp=enabled \
  -Dxauth=enabled \
  -Dwayland_security_context=enabled \
  -Ddconf=enabled \
  -Dlibzstd=enabled \
  -Dsystem_helper=enabled
%meson_build

%install
%meson_install
%find_lang flatpak --all-name

%pre
%sysusers_create_compat %{buildroot}%{_sysusersdir}/flatpak.conf

%check
%if %{with check}
%meson_test
%endif

%post
%systemd_post flatpak-system-helper.service

%preun
%systemd_preun flatpak-system-helper.service

%postun
%systemd_postun_with_restart flatpak-system-helper.service

%files -f flatpak.lang
%license COPYING
%doc NEWS README.md
%{_bindir}/flatpak
%{_bindir}/flatpak-*
%{_libexecdir}/flatpak*
%{_libdir}/libflatpak.so.0*
%{_libdir}/girepository-1.0/Flatpak-1.0.typelib
%{_unitdir}/*
%{_userunitdir}/*
%{_prefix}/lib/systemd/system-environment-generators/*
%{_prefix}/lib/systemd/user-environment-generators/*
%{_sysusersdir}/*
%{_tmpfilesdir}/*
%{_datadir}/flatpak/
%{_datadir}/dbus-1/services/*
%{_datadir}/dbus-1/system-services/*
%{_datadir}/dbus-1/system.d/*
%{_datadir}/polkit-1/actions/*
%{_datadir}/polkit-1/rules.d/*
%{_datadir}/bash-completion/completions/flatpak
%{_datadir}/zsh/site-functions/_flatpak
%{_datadir}/fish/vendor_completions.d/flatpak.fish
%{_datadir}/metainfo/*
%{_mandir}/man1/flatpak*
%{_mandir}/man5/flatpak*
%dir %{_localstatedir}/lib/flatpak

%files devel
%{_includedir}/flatpak/
%{_libdir}/libflatpak.so
%{_libdir}/pkgconfig/flatpak.pc
%{_datadir}/gir-1.0/Flatpak-1.0.gir
%{_datadir}/gtk-doc/html/flatpak/

%changelog
%autochangelog
