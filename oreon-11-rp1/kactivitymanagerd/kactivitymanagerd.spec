%global source0_hash 42c4a8da0068870c16a06cfc4396e3162859317815d7129df98fd4efd35ed88c

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           kactivitymanagerd
Version:        6.8.4
Release:        1%{?dist}
Summary:        System service to manage user activities and track usage patterns
License:        GPL-2.0-only OR GPL-3.0-only
URL:            https://invent.kde.org/plasma/kactivitymanagerd
Source0:        https://download.kde.org/stable/plasma/%{version}/%{name}-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  extra-cmake-modules
BuildRequires:  gettext
BuildRequires:  boost-devel
BuildRequires:  kcrash-devel
BuildRequires:  kdbusaddons-devel
BuildRequires:  kglobalaccel-devel
BuildRequires:  ki18n-devel
BuildRequires:  kio-devel
BuildRequires:  kxmlgui-devel
BuildRequires:  qt6-qtdeclarative-devel

%description
Core components for the KDE Activity concept.

%prep
%oreon_sha256
%autosetup -p1

%build
%cmake -DBUILD_TESTING=ON
%cmake_build

%install
%cmake_install
%oreon_filelist

%oreon_files
%license LICENSES/*

%changelog
%autochangelog
