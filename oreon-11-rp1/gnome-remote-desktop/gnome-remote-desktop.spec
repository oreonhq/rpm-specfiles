# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 3f1444948184590e9777e5e32da8597fed7a08501f63015587b4dba1e523fbd5
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: gnome-remote-desktop
Version: 51.1
Release: 1%{?dist}
Summary: GNOME Remote Desktop screen share service
License: GPL-2.0-or-later
URL: https://gitlab.gnome.org/GNOME/gnome-remote-desktop
Source0: https://download.gnome.org/sources/gnome-remote-desktop/51/gnome-remote-desktop-%{version}.tar.xz
Patch0: gnutls-anontls.patch

Requires: libei%{?_isa} >= 1.3.901
Requires: pipewire%{?_isa} >= 1.2.0

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: patchelf
BuildRequires: gcc-c++
BuildRequires: asciidoc
BuildRequires: systemd-rpm-macros
BuildRequires: glslc
BuildRequires: spirv-tools
BuildRequires: pkgconfig(cairo)
BuildRequires: pkgconfig(epoxy)
BuildRequires: pkgconfig(dbus-1)
BuildRequires: pkgconfig(ffnvcodec)
BuildRequires: pkgconfig(fdk-aac)
BuildRequires: pkgconfig(freerdp3)
BuildRequires: pkgconfig(fuse3)
BuildRequires: pkgconfig(libva)
BuildRequires: pkgconfig(opus)
BuildRequires: pkgconfig(polkit-gobject-1)
BuildRequires: pkgconfig(vulkan)
BuildRequires: pkgconfig(winpr3)
BuildRequires: pkgconfig(gbm)
BuildRequires: pkgconfig(glib-2.0) >= 2.75.0
BuildRequires: pkgconfig(gio-unix-2.0)
BuildRequires: pkgconfig(gnutls)
BuildRequires: pkgconfig(gudev-1.0)
BuildRequires: pkgconfig(libdrm)
BuildRequires: pkgconfig(libei-1.0) >= 1.3.901
BuildRequires: pkgconfig(libnotify)
BuildRequires: pkgconfig(libpipewire-0.3) >= 1.2.0
BuildRequires: pkgconfig(libsecret-1)
BuildRequires: pkgconfig(libvncserver) >= 0.9.11
BuildRequires: pkgconfig(libsystemd)
BuildRequires: pkgconfig(systemd)
BuildRequires: pkgconfig(xkbcommon)
BuildRequires: pkgconfig(tss2-esys)
BuildRequires: pkgconfig(tss2-mu)
BuildRequires: pkgconfig(tss2-rc)
BuildRequires: pkgconfig(tss2-tctildr)
BuildRequires: pkgconfig(krb5)
%endif

%description
GNOME Remote Desktop is a remote desktop and screen sharing service for the
GNOME desktop environment.

%prep
%oreon_sha256
%autosetup -p1

%build
%oreon_meson -Drdp=true -Dvnc=true -Dsystemd=true -Dtests=false
%oreon_meson_build

%install
%oreon_meson_install
rm -f %{buildroot}%{_libdir}/*.la
find %{buildroot} -type f | while read -r f; do
  file -b "$f" | grep -q '^ELF' || continue
  r=$(patchelf --print-rpath "$f")
  if [ -n "$r" ]; then
    chmod u+w "$f"
    patchelf --remove-rpath "$f"
  fi
done
%oreon_filelist

%post
%systemd_post gnome-remote-desktop.service
%systemd_user_post gnome-remote-desktop-handover.service
%systemd_user_post gnome-remote-desktop-headless.service
%systemd_user_post gnome-remote-desktop.service

%preun
%systemd_preun gnome-remote-desktop.service
%systemd_user_preun gnome-remote-desktop-handover.service
%systemd_user_preun gnome-remote-desktop-headless.service
%systemd_user_preun gnome-remote-desktop.service

%postun
%systemd_postun_with_restart gnome-remote-desktop.service
%systemd_user_postun_with_restart gnome-remote-desktop-handover.service
%systemd_user_postun_with_restart gnome-remote-desktop-headless.service
%systemd_user_postun_with_restart gnome-remote-desktop.service

%files -f %{_builddir}/%{name}.files
%license COPYING
%doc README.md
