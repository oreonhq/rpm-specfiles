# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash ac0db229883b3d2aacbbda1700dc12aa69716664df201120926096f066e4796b
%global source1_hash bc8ba16373bcf107fbfecd1391304139040e190640eb8150668bca39a196a8f6
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: papers
Version: 51.1
Release: 1%{?dist}
Summary: View multipage documents
License: GPL-2.0-or-later AND GPL-3.0-or-later AND LGPL-2.0-or-later AND LGPL-2.1-or-later AND MIT AND libtiff AND Apache-2.0 AND BSD-2-Clause AND BSD-3-Clause AND ISC AND Unicode-3.0 AND Unicode-DFS-2016 AND Zlib AND (0BSD OR MIT OR Apache-2.0) AND (Apache-2.0 OR MIT) AND (Apache-2.0 WITH LLVM-exception OR Apache-2.0 OR MIT) AND (BSD-2-Clause OR Apache-2.0 OR MIT) AND (BSD-3-Clause OR Apache-2.0) AND (MIT OR Apache-2.0 OR Zlib) AND (Unlicense OR MIT)
URL: https://apps.gnome.org/Papers/
Source0: https://download.gnome.org/sources/papers/51/papers-%{version}.tar.xz
Source1: papers-%{version}-vendor.tar.xz

Requires: papers-libs%{?_isa} = %{version}-%{release}
Requires: papers-previewer%{?_isa} = %{version}-%{release}
Requires: papers-thumbnailer%{?_isa} = %{version}-%{release}
Requires: hicolor-icon-theme

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: patchelf
BuildRequires: cargo
BuildRequires: rust
BuildRequires: gettext
BuildRequires: appstream
BuildRequires: blueprint-compiler
BuildRequires: itstool
BuildRequires: gi-docgen
BuildRequires: desktop-file-utils
BuildRequires: pkgconfig(cairo)
BuildRequires: pkgconfig(cairo-pdf)
BuildRequires: pkgconfig(cairo-ps)
BuildRequires: pkgconfig(dbus-1)
BuildRequires: pkgconfig(ddjvuapi)
BuildRequires: pkgconfig(exempi-2.0)
BuildRequires: pkgconfig(gdk-pixbuf-2.0)
BuildRequires: pkgconfig(gio-2.0)
BuildRequires: pkgconfig(gio-unix-2.0)
BuildRequires: pkgconfig(glib-2.0)
BuildRequires: pkgconfig(gmodule-2.0)
BuildRequires: pkgconfig(gobject-introspection-1.0)
BuildRequires: pkgconfig(gthread-2.0)
BuildRequires: pkgconfig(gtk4)
BuildRequires: pkgconfig(gtk4-unix-print)
BuildRequires: pkgconfig(libadwaita-1)
BuildRequires: pkgconfig(libarchive)
BuildRequires: pkgconfig(libgxps)
BuildRequires: pkgconfig(libnautilus-extension-4)
BuildRequires: pkgconfig(libsecret-1)
BuildRequires: pkgconfig(libtiff-4)
BuildRequires: pkgconfig(poppler-glib)
BuildRequires: pkgconfig(sysprof-capture-4)
BuildRequires: pkgconfig(libspelling-1)
%endif

%description
Papers is a document viewer for the GNOME desktop. It supports PDF, DjVu, TIFF,
XPS and comic book archives.

%package devel
Summary: Development files for %{name}
Requires: %{name}-libs%{?_isa} = %{version}-%{release}

%description devel
The %{name}-devel package contains libraries and header files for
developing applications that use %{name}.

%package libs
Summary: Libraries for the Papers document viewer

%description libs
This package contains the shared libraries and document backends used by the
Papers document viewer.

%package doc
Summary: Documentation files for papers
BuildArch: noarch

%description doc
This package contains the API documentation for the Papers libraries.

%package nautilus
Summary: Papers extension for nautilus
Requires: %{name}-libs%{?_isa} = %{version}-%{release}
Requires: nautilus%{?_isa}

%description nautilus
This package contains the Papers extension for the nautilus file manager.

%package previewer
Summary: Papers previewer
Requires: %{name}-libs%{?_isa} = %{version}-%{release}

%description previewer
This package contains the Papers previewer used by the file manager.

%package thumbnailer
Summary: Papers thumbnailer
Requires: %{name}-libs%{?_isa} = %{version}-%{release}

%description thumbnailer
This package contains the Papers thumbnailer.

%prep
%oreon_sha256
echo '%{source1_hash}  %{SOURCE1}' | sha256sum -c -
%autosetup -p1
tar -xf %{SOURCE1}

%build
%oreon_cargo_prep vendor
%oreon_meson -Ddjvu=enabled -Dintrospection=enabled -Dtests=false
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
    ('nautilus', ('libpapers-document-properties',)),
    ('previewer', ('papers-previewer',)),
    ('thumbnailer', ('papers-thumbnailer', '/thumbnailers/')),
    ('doc', ('/doc/libpps',)),
    ('libs', ('girepository-1.0', 'libppsdocument-4.0.so.', 'libppsview-4.0.so.', '/lib64/papers', '/lib/papers', '.Document.metainfo.xml')),
]
moved = {name: [] for name, _ in rules}
for suffix in ('.files', '-devel.files'):
    lst = Path(base + suffix)
    if not lst.exists():
        continue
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
%license COPYING
%doc README.md

%files devel -f %{_builddir}/%{name}-devel.files

%files nautilus -f %{_builddir}/%{name}-nautilus.files

%files previewer -f %{_builddir}/%{name}-previewer.files

%files thumbnailer -f %{_builddir}/%{name}-thumbnailer.files

%files doc -f %{_builddir}/%{name}-doc.files

%files libs -f %{_builddir}/%{name}-libs.files
%license COPYING
