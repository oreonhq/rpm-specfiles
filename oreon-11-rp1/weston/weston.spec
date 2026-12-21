%global source0_hash b47216b3530da76d02a3a1acbf1846a9cd41d24caa86448f9c46f78f20b6e0ac

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           weston
Version:        14.0.2
Release:        1%{?dist}
Summary:        Reference implementation of a Wayland compositor
License:        MIT
URL:            https://wayland.freedesktop.org
Source0:        https://gitlab.freedesktop.org/wayland/weston/-/releases/%{version}/downloads/%{name}-%{version}.tar.xz

Patch0:         libdisplay-info-0.3.0.patch

BuildRequires:  oreon-rpm-macros
BuildRequires:  meson
BuildRequires:  ninja-build
BuildRequires:  gcc
BuildRequires:  pkgconf
BuildRequires:  pkgconfig(cairo)
BuildRequires:  pkgconfig(dbus-1)
BuildRequires:  pkgconfig(egl)
BuildRequires:  pkgconfig(gbm)
BuildRequires:  pkgconfig(glesv2)
BuildRequires:  pkgconfig(glu)
BuildRequires:  pkgconfig(lcms2)
BuildRequires:  pkgconfig(libdisplay-info)
BuildRequires:  pkgconfig(libdrm)
BuildRequires:  pkgconfig(libinput)
BuildRequires:  pkgconfig(libjpeg)
BuildRequires:  pkgconfig(libpipewire-0.3)
BuildRequires:  pkgconfig(libpng)
BuildRequires:  pkgconfig(libseat)
BuildRequires:  pkgconfig(libudev)
BuildRequires:  pkgconfig(libva)
BuildRequires:  pkgconfig(libwebp)
BuildRequires:  pkgconfig(mtdev)
BuildRequires:  pkgconfig(pam)
BuildRequires:  pkgconfig(pango)
BuildRequires:  pkgconfig(pangocairo)
BuildRequires:  pkgconfig(pixman-1)
BuildRequires:  pkgconfig(wayland-client)
BuildRequires:  pkgconfig(wayland-protocols)
BuildRequires:  pkgconfig(wayland-scanner)
BuildRequires:  pkgconfig(wayland-server)
BuildRequires:  pkgconfig(xcb)
BuildRequires:  pkgconfig(xcb-composite)
BuildRequires:  pkgconfig(xcb-cursor)
BuildRequires:  pkgconfig(xcb-xfixes)
BuildRequires:  pkgconfig(xcursor)
BuildRequires:  pkgconfig(xkbcommon)
BuildRequires:  xwayland
BuildRequires: pkgconfig(libevdev)
BuildRequires: pkgconfig(x11-xcb)
BuildRequires: pkgconfig(xcb-shm)
BuildRequires: pkgconfig(xcb-xkb)
BuildRequires: pkgconfig(libxml-2.0)

%description
Weston is the reference implementation of a Wayland compositor.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description devel
Headers and development files for %{name}.

%prep
%oreon_sha256
%autosetup -p1

%build
%meson \
  -Dsystemd=false \
  -Dpipewire=true \
  -Dremoting=false \
  -Dbackend-rdp=false \
  -Dbackend-vnc=false \
  -Dbackend-drm-screencast-vaapi=true \
  -Dcolor-management-lcms=true \
  -Dtest-junit-xml=false \
  -Ddefault_library=shared
%meson_build

%install
%meson_install
%oreon_autosplit

%oreon_files
%license COPYING

%oreon_files devel

%changelog
%autochangelog
