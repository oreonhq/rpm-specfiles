# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 1a4eb36ca65cc3b1b936566d677a9786e13c11cd5806e951ac55f3f5ce3984af
%global ansic_major 0
%global ansic_minor 4
%global videodrv_major 25
%global videodrv_minor 2
%global xinput_major 24
%global xinput_minor 4
%global extension_major 10
%global extension_minor 0

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           xorg-server
Version:        21.1.24
Release:        2%{?dist}
Summary:        X.Org X11 X server
License:        MIT
URL:            https://www.x.org
Source0:        https://www.x.org/pub/individual/xserver/xorg-server-%{version}.tar.xz
Source1:        xserver.pamd
Source2:        xserver-sdk-abi-requires

BuildRequires:  oreon-rpm-macros
BuildRequires:  gcc
BuildRequires:  meson
BuildRequires:  pkgconf
BuildRequires:  xorgproto
BuildRequires:  xtrans
BuildRequires:  xorg-x11-util-macros
BuildRequires:  pixman-devel
BuildRequires:  libXau-devel
BuildRequires:  libXdmcp-devel
BuildRequires:  libXfont2-devel
BuildRequires:  libxkbfile-devel
BuildRequires:  libX11-devel
BuildRequires:  libXext-devel
BuildRequires:  libXfixes-devel
BuildRequires:  libXi-devel
BuildRequires:  xkbcomp
BuildRequires:  zlib-devel
BuildRequires:  openssl-devel
BuildRequires:  dbus-devel
BuildRequires:  systemd-devel
BuildRequires:  libpciaccess-devel
BuildRequires:  libxcvt-devel
BuildRequires:  libdrm-devel
BuildRequires:  libepoxy-devel
BuildRequires:  libxshmfence-devel
BuildRequires:  libunwind-devel
BuildRequires:  libselinux-devel
BuildRequires:  audit-libs-devel
BuildRequires:  libglvnd-devel >= 1:1.7.0-5
BuildRequires:  mesa-libGL-devel
BuildRequires:  mesa-libEGL-devel
BuildRequires:  mesa-libgbm-devel

Provides:       Xorg = %{version}-%{release}
Provides:       Xserver
Provides:       xorg-x11-server-Xorg = %{version}-%{release}
Provides:       xorg-x11-server-Xvfb = %{version}-%{release}
Provides:       xorg-x11-server-common = %{version}-%{release}
Provides:       xorg-x11-server-wrapper = %{version}-%{release}
Provides:       xserver-abi(ansic-%{ansic_major}) = %{ansic_minor}
Provides:       xserver-abi(videodrv-%{videodrv_major}) = %{videodrv_minor}
Provides:       xserver-abi(xinput-%{xinput_major}) = %{xinput_minor}
Provides:       xserver-abi(extension-%{extension_major}) = %{extension_minor}
Requires:       xkbcomp
Requires:       xkeyboard-config
Recommends:     xorg-x11-drv-libinput

%description
X.Org X11 X server (Xorg and Xvfb).

%package devel
Summary:        SDK for X server driver module development
Provides:       xorg-x11-server-devel = %{version}-%{release}
Requires:       libpciaccess-devel
Requires:       libXfont2-devel
Requires:       xorgproto
Requires:       xorg-x11-util-macros
Requires:       pixman-devel
Requires:       pkgconf

%description devel
The SDK package provides the developmental files which are necessary for
developing X server driver modules, and for compiling driver modules
outside of the standard X11 source code tree.

%prep
%oreon_sha256
%autosetup -p1 -n xorg-server-%{version}

%build
%meson \
  -Dxorg=true \
  -Dxephyr=false \
  -Dxnest=false \
  -Dxvfb=true \
  -Dglamor=true \
  -Dglx=true \
  -Dudev=true \
  -Dudev_kms=true \
  -Dsystemd_logind=true \
  -Dsuid_wrapper=true \
  -Ddri1=false \
  -Ddri2=true \
  -Ddri3=true \
  -Ddrm=true \
  -Dlinux_acpi=false \
  -Dlinux_apm=false \
  -Dint10=false \
  -Dpciaccess=true \
  -Dlibunwind=true \
  -Dhal=false \
  -Ddga=true \
  -Dxselinux=true \
  -Dsecure-rpc=false \
  -Dsha1=libcrypto \
  -Dxf86-input-inputtest=true \
  -Dfallback_input_driver=libinput \
  -Dlog_dir=%{_localstatedir}/log \
  -Dmodule_dir=%{_libdir}/xorg/modules \
  -Dxkb_output_dir=%{_localstatedir}/lib/xkb \
  -Ddefault_font_path="catalogue:%{_sysconfdir}/X11/fontpath.d,built-ins"
%meson_build

%install
%meson_install
install -D -m 0644 %{SOURCE1} %{buildroot}%{_sysconfdir}/pam.d/xserver
install -D -m 0755 %{SOURCE2} %{buildroot}%{_bindir}/xserver-sdk-abi-requires
mkdir -p %{buildroot}%{_sysconfdir}/X11/xorg.conf.d
cat > %{buildroot}%{_bindir}/xvfb-run <<'XVFB'
#!/bin/sh
args=
while [ $# -gt 0 ]; do
  case "$1" in
    -s) args=$2; shift 2 ;;
    *) break ;;
  esac
done
n=99
while [ -e "/tmp/.X$n-lock" ]; do
  n=$((n + 1))
done
Xvfb :$n $args >/dev/null 2>&1 &
pid=$!
i=0
while [ ! -e "/tmp/.X$n-lock" ] && [ "$i" -lt 50 ]; do
  i=$((i + 1))
  sleep 0.1
done
DISPLAY=:$n "$@"
rc=$?
kill "$pid" 2>/dev/null
wait "$pid" 2>/dev/null
exit "$rc"
XVFB
chmod 0755 %{buildroot}%{_bindir}/xvfb-run
%oreon_autosplit \
  skip:%{_libexecdir}/Xorg.wrap \
  skip:%{_sysconfdir}/pam.d/xserver

main=%{_builddir}/%{name}.files
devel=%{_builddir}/%{name}-devel.files
grep -E '/xserver-sdk-abi-requires$' "$main" >> "$devel" || true
grep -Ev '/xserver-sdk-abi-requires$' "$main" > "$main.new"
mv "$main.new" "$main"

%check
%meson_test

%oreon_files
%license COPYING
%config(noreplace) %{_sysconfdir}/pam.d/xserver
%attr(4755, root, root) %{_libexecdir}/Xorg.wrap
%dir %{_sysconfdir}/X11/xorg.conf.d

%oreon_files devel
%license COPYING

%changelog
%autochangelog
