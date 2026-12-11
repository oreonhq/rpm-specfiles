# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 38732dbec56770968642cfc5ff19a57ecc6bde74d2ae750c9f9198f089c88732
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           decklink
Version:        16.0
Release:        %{autorelease}
Summary:        BlackMagic Design SDK for DeckLink

License:        BSL-1.0
URL:            https://www.blackmagicdesign.com/desktopvideo_sdk
Source0:        %{name}-%{version}.tar.gz

BuildArch:      noarch

BuildRequires:  oreon-rpm-macros

%description
This is a bare version of the DeckLink SDK from BlackMagic Design. The
original, fully featured with examples, can be found at
https://www.blackmagicdesign.com/desktopvideo_sdk

The C++ Header and Source files are licensed under the Boost License
with the copyright owned by BlackMagic Design. This license is an OSI
approved MIT-like and compatible with the GPLv2.

%package devel
Summary: BlackMagic Design SDK for DeckLink - header files
Provides: %{name}-static = %{version}-%{release}

%description devel
This is a bare version of the DeckLink SDK from BlackMagic Design. The
original, fully featured with examples, can be found at
https://www.blackmagicdesign.com/desktopvideo_sdk

The C++ Header and Source files are licensed under the Boost License
with the copyright owned by BlackMagic Design. This license is an OSI
approved MIT-like and compatible with the GPLv2.

%prep
%oreon_sha256
%autosetup -n %{name}-%{version} -p1

%build

%install
install -d %{buildroot}%{_includedir}/decklink
install -pm644 Linux/include/*.{h,cpp} %{buildroot}%{_includedir}/decklink

%files devel
%dir %{_includedir}/decklink
%{_includedir}/decklink/DeckLinkAPI*.h
%{_includedir}/decklink/DeckLinkAPIDispatch*.cpp
%{_includedir}/decklink/LinuxCOM.h

%changelog
%autochangelog
