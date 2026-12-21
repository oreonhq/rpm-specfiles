# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash fe4d04223b85add8bef6a2dd6452ef6f9bb1c0eb52ba036564c9aa8d1dd9dee2
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

%global commit 3ded00c9985a5108cfc7591a309f9a23d57a8cba
%global date 20251205
%global shortcommit %(c=%{commit}; echo ${c:0:7})

Name: usbmuxd
Version: 1.1.1^%{date}git%{shortcommit}
Release: 1%{?dist}
Summary: Daemon for communicating with Apple's iOS devices
License: GPL-3.0-only OR GPL-2.0-only
URL: https://libimobiledevice.org
Source0: https://github.com/libimobiledevice/usbmuxd/archive/%{commit}/usbmuxd-%{commit}.tar.gz
Source1: usbmuxd.sysusers
Source2: usbmuxd.tmpfiles

Requires: systemd-udev
Recommends: systemd
%{?sysusers_requires_compat}

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: make
BuildRequires: autoconf
BuildRequires: automake
BuildRequires: libtool
BuildRequires: make
BuildRequires: sed
BuildRequires: systemd-rpm-macros
BuildRequires: pkgconfig(libimobiledevice-1.0)
BuildRequires: pkgconfig(libplist-2.0)
BuildRequires: pkgconfig(libusb-1.0)
BuildRequires: pkgconfig(udev)
%endif

%description
usbmuxd is a daemon used for communicating with Apple's iPod Touch, iPhone,
iPad and Apple TV devices. It allows multiple services on the device to be
accessed simultaneously.

%prep
%oreon_sha256
%autosetup -n usbmuxd-%{commit} -p1
echo %{version} > .tarball-version
sed -i 's/OWNER="usbmux"/OWNER="usbmuxd"/' udev/39-usbmuxd.rules.in
sed -i 's/--user usbmux/--user usbmuxd/' systemd/usbmuxd.service.in

%build
NOCONFIGURE=1 ./autogen.sh
%oreon_configure
%oreon_make

%install
%oreon_make_install
mkdir -p %{buildroot}%{_localstatedir}/lib/lockdown
install -Dpm0644 %{SOURCE1} %{buildroot}%{_sysusersdir}/usbmuxd.conf
install -Dpm0644 %{SOURCE2} %{buildroot}%{_tmpfilesdir}/usbmuxd.conf
%oreon_filelist

%pre
%sysusers_create_compat %{SOURCE1}

%post
%systemd_post usbmuxd.service

%preun
%systemd_preun usbmuxd.service

%postun
%systemd_postun_with_restart usbmuxd.service

%files -f %{_builddir}/%{name}.files
%license COPYING.GPLv2
%license COPYING.GPLv3
%doc AUTHORS README.md
%attr(2775,usbmuxd,usbmuxd) %dir %{_localstatedir}/lib/lockdown
