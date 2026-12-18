%global source0_hash 49dd87d18cb229384264d2f69cb5a51f14f61a111e9227bfedb91b3ca8c39643

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           weston
Version:        16.0.2
Release:        1%{?dist}
Summary:        Reference implementation of a Wayland compositor
License:        MIT
URL:            https://wayland.freedesktop.org
Source0:        https://gitlab.freedesktop.org/wayland/weston/-/releases/%{version}/downloads/%{name}-%{version}.tar.xz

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
BuildRequires:  pkgconfig(xcb-xfixes)
BuildRequires:  pkgconfig(xcb-cursor)
BuildRequires:  pkgconfig(x11)
BuildRequires:  pkgconfig(cairo-xcb)
BuildRequires:  pkgconfig(wayland-cursor)
BuildRequires:  pkgconfig(wayland-egl)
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
  -Dbackend-pipewire=true \
  -Ddeprecated-remoting=false \
  -Dbackend-rdp=false \
  -Dbackend-vnc=false \
  -Drenderer-vulkan=false \
  -Dshell-lua=false \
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
