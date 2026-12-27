# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 8961851ab75f760dd64486f474d192758922ba6087bc3abf57b6cc7e356fd75a
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           distrobox
Version:        2.0.0
Release:        1%{?dist}
Summary:        Use any Linux distribution inside your terminal
License:        GPL-3.0-only
URL:            https://github.com/89luca89/distrobox
BuildArch:      noarch
Source0:        https://github.com/89luca89/distrobox/archive/refs/tags/%{version}/%{name}-%{version}.tar.gz

BuildRequires:  oreon-rpm-macros

Requires:       (docker or podman)
Requires:       bash
Requires:       coreutils
Requires:       curl
Requires:       findutils
Requires:       sed

%description
Distrobox uses podman or docker to create containers using the Linux
distribution of your choice. Created containers are tightly integrated
with the host, sharing HOME, external storage, USB devices, audio, and X11.

%prep
%oreon_sha256
%autosetup -p1

%build

%install
./install --prefix %{buildroot}%{_prefix}
%oreon_autosplit nodevel

%oreon_files
%license COPYING.md

%changelog
%autochangelog
