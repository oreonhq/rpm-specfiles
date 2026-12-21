# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 11e3784441cd59a4696b47ed458dddaacf5b1b616f71686d6738fdbaa4809db1
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: nautilus
Version: 51.2
Release: 1%{?dist}
Summary: File manager for GNOME
License: GPL-3.0-or-later
URL: https://apps.gnome.org/Nautilus/
Source0: https://download.gnome.org/sources/nautilus/51/nautilus-%{version}.tar.xz

Requires: gnome-autoar%{?_isa}
Requires: gsettings-desktop-schemas%{?_isa}
Requires: gvfs%{?_isa}
Requires: nautilus-extensions%{?_isa} = %{version}-%{release}
Requires: localsearch
Recommends: gvfs-fuse%{?_isa}
Recommends: glycin-thumbnailer%{?_isa}

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: patchelf
BuildRequires: desktop-file-utils
BuildRequires: gcc-c++
BuildRequires: gettext
BuildRequires: pkgconfig(gexiv2-0.16)
BuildRequires: pkgconfig(gi-docgen)
BuildRequires: pkgconfig(glib-2.0) >= 2.80
BuildRequires: pkgconfig(gnome-autoar-0)
BuildRequires: pkgconfig(gnome-desktop-4)
BuildRequires: pkgconfig(gobject-introspection-1.0)
BuildRequires: pkgconfig(gsettings-desktop-schemas)
BuildRequires: pkgconfig(gstreamer-pbutils-1.0)
BuildRequires: pkgconfig(gstreamer-tag-1.0)
BuildRequires: pkgconfig(gtk4)
BuildRequires: pkgconfig(libadwaita-1)
BuildRequires: pkgconfig(cloudproviders)
BuildRequires: pkgconfig(libportal)
BuildRequires: pkgconfig(libportal-gtk4)
BuildRequires: pkgconfig(libseccomp)
BuildRequires: pkgconfig(libselinux)
BuildRequires: pkgconfig(libxml-2.0)
BuildRequires: pkgconfig(tracker-sparql-3.0)
BuildRequires: pkgconfig(x11)
BuildRequires: appstream
BuildRequires: localsearch
BuildRequires: pkgconfig(glycin-gtk4-2)
BuildRequires: blueprint-compiler
%endif

%description
Nautilus is the file manager and graphical shell for the GNOME desktop
that makes it easy to manage your files and the rest of your system.
It allows to browse directories on local and remote filesystems, preview
files and launch applications associated with them.
It is also responsible for handling the icons on the GNOME desktop.

%package devel
Summary: Development files for %{name}
Requires: %{name}%{?_isa} = %{version}-%{release}
Requires: nautilus-extensions%{?_isa} = %{version}-%{release}

%description devel
The %{name}-devel package contains libraries and header files for
developing applications that use %{name}.

%package extensions
Summary: Nautilus extensions library
Requires: nautilus%{?_isa} = %{version}-%{release}

%description extensions
This package provides the libraries used by nautilus extensions.

%prep
%oreon_sha256
%autosetup -p1

%build
%oreon_meson -Ddocs=true -Dextensions=true -Dintrospection=true -Dselinux=true -Dcloudproviders=true -Dtests=none
%oreon_meson_build

%install
%oreon_meson_install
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
    ('extensions', ('libnautilus-extension.so.4', 'Nautilus-4.1.typelib')),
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

%files -f %{_builddir}/%{name}.files
%dir %{_datadir}/gnome-shell
%dir %{_datadir}/gnome-shell/search-providers
%license LICENSE
%doc NEWS README.md

%files devel -f %{_builddir}/%{name}-devel.files

%files extensions -f %{_builddir}/%{name}-extensions.files
%license libnautilus-extension/LICENSE
%dir %{_libdir}/nautilus
%dir %{_libdir}/nautilus/extensions-4
