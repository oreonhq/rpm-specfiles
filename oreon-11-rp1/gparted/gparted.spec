# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 67388ac405f9fe92a40636cb03b0e1e0bb6403ad89ccc174b2ff190ef6f32349

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           gparted
Version:        1.8.1
Release:        1%{?dist}
Summary:        Graphical disk partition editor
License:        GPL-2.0-or-later
URL:            https://gparted.org
Source0:        https://downloads.sourceforge.net/gparted/%{name}-%{version}.tar.gz

BuildRequires:  oreon-rpm-macros
BuildRequires:  clang
BuildRequires:  make
BuildRequires:  automake
BuildRequires:  libtool
BuildRequires:  gettext-devel
BuildRequires:  itstool
BuildRequires:  yelp-tools
BuildRequires:  libxml2
BuildRequires:  pkgconf
BuildRequires:  pkgconfig(gtkmm-3.0)
BuildRequires:  pkgconfig(libparted)
BuildRequires:  pkgconfig(uuid)
BuildRequires:  pkgconfig(polkit-agent-1)
BuildRequires:  polkit

Requires:       polkit
Requires:       xhost
Requires:       util-linux
Requires:       e2fsprogs
Requires:       dosfstools
Requires:       mtools
Requires:       btrfs-progs
Requires:       xfsprogs
Requires:       exfatprogs
Requires:       f2fs-tools
Requires:       ntfsprogs

%description
GParted is a graphical partition editor for creating, reorganizing and
deleting disk partitions. It uses libparted and filesystem specific tools
to create, resize, move, check, label and copy partitions and the file
systems on them.

%prep
%oreon_sha256
%autosetup -p1

%build
%configure --enable-libparted-dmraid --enable-xhost-root
%make_build

%install
%make_install
%oreon_filelist

%oreon_files
%license COPYING
%doc AUTHORS ChangeLog README

%changelog
%autochangelog
