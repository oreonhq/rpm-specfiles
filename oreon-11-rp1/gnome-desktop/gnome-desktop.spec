# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 9ebeb9f1769d3c310caeadd921ab34c8f264b92937740518b3bc859a579a6912
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: gnome-desktop
Version: 51.0
Release: 1%{?dist}
Summary: gnome-desktop
License: LGPL-2.1-or-later AND GPL-2.0-or-later
URL: https://download.gnome.org
Source0: https://download.gnome.org/sources/gnome-desktop/51/gnome-desktop-51.0.tar.xz

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: patchelf
BuildRequires: gettext
BuildRequires: pkgconfig(glib-2.0) >= 2.53.0
BuildRequires: pkgconfig(gio-2.0) >= 2.53.0
BuildRequires: pkgconfig(gio-unix-2.0) >= 2.53.0
BuildRequires: pkgconfig(gdk-pixbuf-2.0) >= 2.36.5
BuildRequires: pkgconfig(gtk+-3.0) >= 3.3.6
BuildRequires: pkgconfig(gtk4) >= 4.12.0
BuildRequires: pkgconfig(gsettings-desktop-schemas) >= 3.27.0
BuildRequires: pkgconfig(fontconfig)
BuildRequires: pkgconfig(iso-codes)
BuildRequires: pkgconfig(xkeyboard-config)
BuildRequires: pkgconfig(libseccomp)
BuildRequires: pkgconfig(libsystemd)
BuildRequires: pkgconfig(libudev)
BuildRequires: pkgconfig(gobject-introspection-1.0)
BuildRequires: hwdata
BuildRequires: bubblewrap
BuildRequires: itstool
BuildRequires: yelp-tools
BuildRequires: pkgconfig(xkbregistry)
BuildRequires: gtk-doc
%endif

%description
gnome-desktop

%package -n libgnome-desktop-3
Summary: libgnome-desktop-3

%description -n libgnome-desktop-3
libgnome-desktop-3

%package -n libgnome-bg-4
Summary: libgnome-bg-4

%description -n libgnome-bg-4
libgnome-bg-4

%package -n libgnome-qr-4
Summary: libgnome-qr-4

%description -n libgnome-qr-4
libgnome-qr-4

%package -n libgnome-qr-gtk-4
Summary: libgnome-qr-gtk-4

%description -n libgnome-qr-gtk-4
libgnome-qr-gtk-4

%package devel
Summary: gnome-desktop
Requires: gnome-desktop%{?_isa} = %{version}-%{release}
Requires: libgnome-desktop-3%{?_isa} = %{version}-%{release}
Requires: libgnome-bg-4%{?_isa} = %{version}-%{release}
Requires: libgnome-qr-4%{?_isa} = %{version}-%{release}
Requires: libgnome-qr-gtk-4%{?_isa} = %{version}-%{release}
Recommends: gnome-desktop-doc = %{version}-%{release}

%description devel
gnome-desktop

%package doc
Summary: Documentation files for gnome-desktop
BuildArch: noarch
Recommends: gnome-desktop-devel = %{version}-%{release}

%description doc
This package contains developer documentation for gnome-desktop.

%prep
%oreon_sha256
%autosetup -p1

%build
%oreon_meson -Dgtk_doc=true
%oreon_meson_build

%install
%oreon_meson_install
rm -f %{buildroot}%{_libdir}/*.la
find %{buildroot} -type f | while read -r f; do
  file -b "$f" | grep -q '^ELF' || continue
  r=$(patchelf --print-rpath "$f")
  if [ -n "$r" ]; then
    chmod u+w "$f"
    patchelf --remove-rpath "$f"
  fi
done
%oreon_filelist_devel
python3 - %{_builddir}/%{name} << 'PY'
import sys
from pathlib import Path
base = sys.argv[1]
rules = [
    ('doc', ('/share/gtk-doc/',)),
]
moved = {name: [] for name, _ in rules}
for suffix in ('.files', '-devel.files'):
    lst = Path(base + suffix)
    keep = []
    for line in lst.read_text().splitlines():
        item = line.split()[-1] if line else ''
        for name, needles in rules:
            if any(n in item for n in needles):
                moved[name].append(line)
                break
        else:
            keep.append(line)
    lst.write_text('\n'.join(keep) + ('\n' if keep else ''))
for name, lines in moved.items():
    out = Path(base + '-' + name + '.files')
    prev = out.read_text().splitlines() if name == 'devel' and out.exists() else []
    out.write_text('\n'.join(prev + lines) + ('\n' if prev + lines else ''))
PY
python3 - %{_builddir}/%{name}.files << 'PY'
import sys
from pathlib import Path
subs = {
    "libgnome-desktop-3": ["/libgnome-desktop-3.so.", "/gnome-desktop-3.so."],
    "libgnome-bg-4": ["/libgnome-bg-4.so.", "/gnome-bg-4.so."],
    "libgnome-qr-4": ["/libgnome-qr-4.so.", "/gnome-qr-4.so."],
    "libgnome-qr-gtk-4": ["/libgnome-qr-gtk-4.so.", "/gnome-qr-gtk-4.so."],
}
main = Path(sys.argv[1])
rows = main.read_text().splitlines()
keep = []
moved = {key: [] for key in subs}
for line in rows:
    item = line.split()[-1] if line else ''
    hit = ''
    for key, globs in subs.items():
        if any(glob in item for glob in globs):
            hit = key
            break
    if hit:
        moved[hit].append(line)
    else:
        keep.append(line)
main.write_text('\n'.join(keep) + ('\n' if keep else ''))
for key, lines in moved.items():
    Path(str(main.parent / (key + '.files'))).write_text('\n'.join(lines) + ('\n' if lines else ''))
PY

%files -f %{_builddir}/%{name}.files
%license COPYING COPYING.LIB

%files devel -f %{_builddir}/%{name}-devel.files

%files -n libgnome-desktop-3 -f %{_builddir}/libgnome-desktop-3.files

%files -n libgnome-bg-4 -f %{_builddir}/libgnome-bg-4.files

%files -n libgnome-qr-4 -f %{_builddir}/libgnome-qr-4.files

%files -n libgnome-qr-gtk-4 -f %{_builddir}/libgnome-qr-gtk-4.files

%files doc -f %{_builddir}/%{name}-doc.files
