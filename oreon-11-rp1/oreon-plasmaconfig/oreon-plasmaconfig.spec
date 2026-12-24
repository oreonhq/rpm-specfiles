# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 70f5897ae07b069b5267e26ea930866c9c8f4bada02f71cb21bbae846ab7f8c4
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           oreon-plasmaconfig
Version:        11
Release:        7%{?dist}
Summary:        Oreon Plasma look-and-feel package

License:        GPL-2.0-or-later
URL:            https://oreonhq.com/
Source0:        %{name}-%{version}.tar.gz
Source1:        kdeglobals
Source2:        kscreenlockerrc
BuildArch:      noarch

BuildRequires:  oreon-rpm-macros

Requires:       plasma-workspace
Requires:       oreon-backgrounds
Requires:       ocean-sound-theme

%description
Oreon look-and-feel package for KDE Plasma.

%prep
%oreon_sha256
%setup -q

%install
mkdir -p %{buildroot}%{_datadir}/plasma/look-and-feel
cp -a org.oreonproject.oreon.desktop %{buildroot}%{_datadir}/plasma/look-and-feel/
mkdir -p %{buildroot}%{_datadir}/wallpapers/Oreon11/contents/images
mkdir -p %{buildroot}%{_datadir}/wallpapers/Oreon11/contents/images_dark
cat > %{buildroot}%{_datadir}/wallpapers/Oreon11/metadata.json <<'JSON'
{
    "KPackageStructure": "Plasma/Wallpaper",
    "KPlugin": {
        "Authors": [
            {
                "Email": "packaging@oreonhq.com",
                "Name": "Oreon"
            }
        ],
        "Id": "Oreon11",
        "Name": "Oreon Default",
        "License": "LicenseRef-Oreon"
    }
}
JSON
ln -s ../../../../backgrounds/oreon-day.jpg %{buildroot}%{_datadir}/wallpapers/Oreon11/contents/images/6000x3375.jpg
ln -s ../../../../backgrounds/oreon-night.jpg %{buildroot}%{_datadir}/wallpapers/Oreon11/contents/images_dark/6000x3375.jpg
install -D -m 0644 %{SOURCE1} %{buildroot}%{_sysconfdir}/xdg/kdeglobals
install -D -m 0644 %{SOURCE2} %{buildroot}%{_sysconfdir}/xdg/kscreenlockerrc
%oreon_autosplit skip:%{_sysconfdir}/xdg/kdeglobals skip:%{_sysconfdir}/xdg/kscreenlockerrc

%oreon_files
%config(noreplace) %{_sysconfdir}/xdg/kdeglobals
%config(noreplace) %{_sysconfdir}/xdg/kscreenlockerrc

%changelog
%autochangelog
