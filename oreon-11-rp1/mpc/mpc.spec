# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 5994b855611f1dcd40f91791a2c3e29214d77e5726bc57625eea4e68aa774c88

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap
Name:             mpc
Summary:          Command-line client for MPD
Version:        0.36
Release:        1%{?dist}

License:          GPL-2.0-or-later
URL:              http://www.musicpd.org/
Source0:        http://www.musicpd.org/download/mpc/0/mpc-%{version}.tar.xz
BuildRequires:    bash-completion
BuildRequires:    libmpdclient-devel >= 2.3
BuildRequires:    meson
BuildRequires:    python3-sphinx
BuildRequires:    gcc
BuildRequires:    rsync
BuildRequires:  oreon-rpm-macros

%description
A client for MPD, the Music Player Daemon. mpc connects to a MPD running
on a machine via a network.

%prep
%oreon_sha256

%autosetup

%build
%meson
%meson_build

%install
%meson_install
install -p -D -m0644 contrib/mpc-completion.bash %{buildroot}%{bash_completions_dir}/%{name}
for i in mpd-m3u-handler.sh mpd-pls-handler.sh; do
    install -p -D -m0755 %{buildroot}%{_datadir}/doc/%{name}/contrib/${i} \
        %{buildroot}%{_libexecdir}/%{name}/${i}
done
rm -rf %{buildroot}%{_pkgdocdir}/contrib
rm -f %{buildroot}%{_pkgdocdir}/COPYING
rm -f %{buildroot}%{_pkgdocdir}/html/.buildinfo


%files
%license COPYING
%{_bindir}/%{name}
%{_mandir}/man1/%{name}.1*
%{bash_completions_dir}/%{name}
%{_libexecdir}/%{name}
%{_pkgdocdir}



%changelog
%autochangelog
