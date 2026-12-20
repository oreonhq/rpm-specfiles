%global source0_hash c1149ecf010d7cf717952325c54f3cd78e75b435758b6d09172b0445be477537

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           xauth
Version:        1.1.4
Release:        2%{?dist}
Summary:        X authentication utility
License:        MIT
URL:            https://xorg.freedesktop.org
Source0:        https://xorg.freedesktop.org/releases/individual/app/%{name}-%{version}.tar.gz

BuildRequires:  oreon-rpm-macros
BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  pkgconf
BuildRequires:  pkgconfig(x11)
BuildRequires:  pkgconfig(xau)
BuildRequires:  pkgconfig(xext)
BuildRequires:  pkgconfig(xmu)
BuildRequires:  pkgconfig(xtrans)

Provides:       xorg-x11-xauth = %{version}-%{release}
Provides:       xorg-x11-xauth%{?_isa} = %{version}-%{release}

%description
The xauth program is used to edit and display the authorization information
used in connecting to the X server.

%prep
%oreon_sha256
%autosetup -p1

%build
%configure
%make_build

%install
%make_install
%oreon_filelist

%oreon_files
%license COPYING

%changelog
%autochangelog
