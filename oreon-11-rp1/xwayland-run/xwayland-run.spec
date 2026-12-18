%global source0_hash 1e597ca87c853ffbbc706230d3301f1c9d4c114ba78bcb704e15a1882ae9caae

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           xwayland-run
Version:        0.0.6
Release:        1%{?dist}
Summary:        Utilities around Xwayland for running headless applications
License:        GPL-2.0-or-later
URL:            https://gitlab.freedesktop.org/ofourdan/xwayland-run
Source0:        %{url}/-/archive/%{version}/%{name}-%{version}.tar.gz
BuildArch:      noarch

BuildRequires:  oreon-rpm-macros
BuildRequires:  meson
BuildRequires:  ninja-build
BuildRequires:  python3-devel

Requires:       python3
Requires:       weston
Requires:       xauth
Requires:       xwayland

%description
Utilities around Xwayland and Wayland compositors for running headless
applications.

%prep
%oreon_sha256
%autosetup -p1

%build
%meson -Dcompositor=weston
%meson_build

%install
%meson_install
%oreon_filelist

%oreon_files
%license COPYING

%changelog
%autochangelog
