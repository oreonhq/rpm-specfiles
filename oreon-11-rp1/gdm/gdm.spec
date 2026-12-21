# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash b9e5f940ba8a4a2a488f84f756c1be5b79c520931e054e82db4fe91d37feb03d
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: gdm
Version: 51.2
Release: 1%{?dist}
Summary: GNOME Display Manager
License: GPL-2.0-or-later
URL: https://wiki.gnome.org/Projects/GDM
Source0: https://download.gnome.org/sources/gdm/51/gdm-%{version}.tar.xz
Source1: org.gnome.login-screen.gschema.override
Source2: gdm.sysusers
Patch0: 0001-Honor-initial-setup-being-disabled-by-distro-install.patch
Patch1: 0001-data-add-system-dconf-databases-to-gdm-profile.patch
Patch2: 0001-Add-headless-session-files.patch

%{?sysusers_requires_compat}
Requires: accountsservice
Requires: dbus
Requires: dconf
Requires: gnome-session
Requires: gnome-session-wayland-session
Requires: gnome-settings-daemon
Requires: gnome-shell
Requires: gnome-keyring-pam
Requires: iso-codes
Requires: libXau
Requires: pam
Requires: util-linux
Requires: systemd
Requires: oreon-logos
Requires: xorg-x11-xinit

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: patchelf
BuildRequires: gettext
BuildRequires: dconf
BuildRequires: pam-devel
BuildRequires: which
BuildRequires: desktop-file-utils
BuildRequires: yelp-tools
BuildRequires: systemd-rpm-macros
BuildRequires: pkgconfig(accountsservice) >= 0.6.35
BuildRequires: pkgconfig(audit)
BuildRequires: pkgconfig(check)
BuildRequires: pkgconfig(dconf)
BuildRequires: pkgconfig(gio-2.0)
BuildRequires: pkgconfig(gio-unix-2.0)
BuildRequires: pkgconfig(glib-2.0)
BuildRequires: pkgconfig(gobject-introspection-1.0)
BuildRequires: pkgconfig(gudev-1.0) >= 232
BuildRequires: pkgconfig(iso-codes)
BuildRequires: pkgconfig(json-glib-1.0) >= 1.2.0
BuildRequires: pkgconfig(libkeyutils)
BuildRequires: pkgconfig(libselinux)
BuildRequires: pkgconfig(libsystemd)
BuildRequires: pkgconfig(ply-boot-client)
BuildRequires: pkgconfig(polkit-gobject-1)
BuildRequires: pkgconfig(systemd)
BuildRequires: pkgconfig(x11)
BuildRequires: pkgconfig(xau)
%endif

%description
GDM, the GNOME Display Manager, handles authentication-related backend functionality for logging in a user and unlocking the user's session after it has been locked. GDM also provides functionality for initiating user-switching, so more than one user can be logged in at the same time.

%package devel
Summary: Development files for gdm
Requires: gdm%{?_isa} = %{version}-%{release}
Provides: gdm-pam-extensions-devel = %{version}-%{release}

%description devel
The gdm-devel package contains libraries and header files for
developing applications that use gdm.

%prep
%oreon_sha256
%autosetup -p1

%build
%oreon_meson -Ddbus-sys=%{_datadir}/dbus-1/system.d -Ddefault-path=/usr/local/bin:/usr/bin -Ddefault-pam-config=redhat -Ddistro=redhat -Dx11-support=true
%oreon_meson_build

%install
%oreon_meson_install
cp -a %{SOURCE1} %{buildroot}%{_datadir}/glib-2.0/schemas
install -p -m644 -D %{SOURCE2} %{buildroot}%{_sysusersdir}/%{name}.conf
mkdir -p %{buildroot}%{_sysconfdir}/dconf/db/gdm.d/locks
ln -sf ../X11/xinit/Xsession %{buildroot}%{_sysconfdir}/gdm/
rm -f %{buildroot}%{_libdir}/*.la
find %{buildroot} -type f | while read -r f; do
  file -b "$f" | grep -q '^ELF' || continue
  r=$(patchelf --print-rpath "$f")
  if [ -n "$r" ]; then
    chmod u+w "$f"
    patchelf --remove-rpath "$f"
  fi
done
%oreon_filelist_devel

%pre
%sysusers_create_compat %{SOURCE2}

%post
%systemd_post gdm.service

%preun
%systemd_preun gdm.service

%postun
%systemd_postun gdm.service

%files -f %{_builddir}/%{name}.files
%license COPYING
%doc AUTHORS NEWS README.md
%dir %{_sysconfdir}/dconf/db/gdm.d
%dir %{_sysconfdir}/dconf/db/gdm.d/locks

%files devel -f %{_builddir}/%{name}-devel.files
