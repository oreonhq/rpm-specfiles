# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 3f4d5c97094c4f84206baf33df009658dc9947e1f58626461afbb775021a114f

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           centrio-installer
Version:        2.0
Release:        6%{?dist}
Summary:        Oreon live installer
License:        GPL-2.0-or-later
URL:            https://github.com/oreonhq/centrio
BuildArch:      noarch
Source0:        https://tarballs.oreonhq.com/centrio-%{version}.tar.xz
Source1:        liveinst.desktop
Source2:        centrio-live-sudoers

BuildRequires:  oreon-rpm-macros
BuildRequires:  python3-devel

Requires:       pyside6
Requires:       qt6-qtbase
Requires:       qt6-qtwayland
Requires:       python3-gobject
Requires:       python3-blockdev
Requires:       libblockdev-lvm
Requires:       python3-bytesize
Requires:       cryptsetup
Requires:       xfsprogs
Requires:       dosfstools

%description
Centrio is the Oreon installer. It runs in the live session.

%prep
%oreon_sha256
%autosetup -n centrio-%{version}

%install
mkdir -p %{buildroot}%{_datadir}/centrio/ui
mkdir -p %{buildroot}%{_datadir}/centrio/icons
mkdir -p %{buildroot}%{_datadir}/centrio/locale
mkdir -p %{buildroot}%{_datadir}/applications
mkdir -p %{buildroot}%{_datadir}/icons/hicolor/scalable/apps
mkdir -p %{buildroot}%{_sysconfdir}/sudoers.d

install -p -m 0440 %{SOURCE2} %{buildroot}%{_sysconfdir}/sudoers.d/99-centrio-live
install -p -m 0644 src/*.py %{buildroot}%{_datadir}/centrio/
install -p -m 0644 src/ui/*.py %{buildroot}%{_datadir}/centrio/ui/
if ls icons/*.svg >/dev/null 2>&1; then
  install -p -m 0644 icons/*.svg %{buildroot}%{_datadir}/centrio/icons/
fi
if [ -d locale ] && [ "$(ls -A locale)" ]; then
  cp -a locale/* %{buildroot}%{_datadir}/centrio/locale/
fi
install -p -m 0644 %{SOURCE1} %{buildroot}%{_datadir}/applications/
install -p -m 0644 icons/centrio.svg %{buildroot}%{_datadir}/icons/hicolor/scalable/apps/centrio.svg
%oreon_filelist

%check
test -f src/main.py

%oreon_files

%changelog
%autochangelog
