# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 0c3bc4785ee3be3b89f93abb7cc0a9f60e56989e81319af140a4b60403b18f80
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           distrobox
Version:        1.8.2.5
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

%files
%license COPYING.md
%doc README.md
%{_bindir}/distrobox*
%{_datadir}/applications/distrobox.desktop
%{_datadir}/bash-completion/completions/distrobox*
%{_datadir}/zsh/site-functions/_distrobox*
%{_datadir}/icons/hicolor/*/apps/terminal-distrobox-icon.*
%{_mandir}/man1/distrobox*.1*

%changelog
%autochangelog
