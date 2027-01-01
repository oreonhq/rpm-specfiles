%global source0_hash 8961851ab75f760dd64486f474d192758922ba6087bc3abf57b6cc7e356fd75a
%global source1_hash 2cf0105b8e1ca287539ae64fdd4b1ea151f9813dcc988615127f84021603b584
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name:           distrobox
Version:        2.0.0
Release:        1%{?dist}
Summary:        Use any Linux distribution inside your terminal
License:        GPL-3.0-only
URL:            https://github.com/89luca89/distrobox
Source0:        https://github.com/89luca89/distrobox/archive/refs/tags/%{version}/%{name}-%{version}.tar.gz
Source1:        https://tarballs.oreonhq.com/%{name}-%{version}-vendor.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  golang
BuildRequires:  make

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
echo '%{source1_hash}  %{SOURCE1}' | sha256sum -c -
%autosetup -p1
tar -xf %{SOURCE1}

%build
GOFLAGS="-mod=vendor" make build VERSION=%{version}

%install
GOFLAGS="-mod=vendor" make PREFIX=%{_prefix} DESTDIR=%{buildroot} VERSION=%{version} install
%oreon_autosplit nodevel

%oreon_files
%license COPYING.md

%changelog
%autochangelog
