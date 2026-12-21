# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash a9ebc78e6d662c71ace0acb950b0bfa096e2d37427f7d7f81aac2d2ce96f8da4
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: gtk-vnc
Version: 1.6.1
Release: 1%{?dist}
Summary: VNC viewer widget for GTK
License: LGPL-2.1-or-later
URL: https://gitlab.gnome.org/GNOME/gtk-vnc
Source0: https://download.gnome.org/sources/gtk-vnc/1.6/gtk-vnc-%{version}.tar.xz

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: patchelf
BuildRequires: gettext
BuildRequires: python3-devel
BuildRequires: gnutls-devel
BuildRequires: gmp-devel
BuildRequires: cyrus-sasl-devel
BuildRequires: zlib-devel
BuildRequires: gobject-introspection-devel
BuildRequires: gtk3-devel
BuildRequires: vala
BuildRequires: pulseaudio-libs-devel
BuildRequires: perl-podlators
BuildRequires: gi-docgen
%endif

%description
gtk-vnc is a VNC viewer widget for GTK. It is built using coroutines allowing
it to be completely asynchronous while remaining single threaded.

%package -n gvnc
Summary: A GObject for communicating with a VNC server

%description -n gvnc
gvnc is a GObject for managing a VNC connection. It provides all the
client-side RFB protocol handling and is a building block of gtk-vnc.

%package -n gvnc-devel
Summary: Libraries, includes, etc. to compile with the gvnc library
Requires: gvnc%{?_isa} = %{version}-%{release}
Requires: pkgconfig

%description -n gvnc-devel
gvnc is a GObject for managing a VNC connection.

Libraries, includes, etc. to compile with the gvnc library.

%package -n gvncpulse
Summary: A Pulse Audio bridge for VNC connections
Requires: gvnc%{?_isa} = %{version}-%{release}

%description -n gvncpulse
gvncpulse is a bridge to the Pulse Audio system for VNC.
It allows VNC clients to play back audio from the remote machine.

%package -n gvncpulse-devel
Summary: Libraries, includes, etc. to compile with the gvncpulse library
Requires: gvncpulse%{?_isa} = %{version}-%{release}
Requires: pkgconfig

%description -n gvncpulse-devel
gvncpulse is a bridge to the Pulse Audio system for VNC.

Libraries, includes, etc. to compile with the gvncpulse library.

%package -n gvnc-tools
Summary: Command line VNC tools
Requires: gvnc%{?_isa} = %{version}-%{release}

%description -n gvnc-tools
Provides useful command line utilities for interacting with VNC servers.
Includes the gvnccapture program for capturing screenshots of a VNC desktop.

%package -n gtk-vnc2
Summary: A GTK3 widget for VNC clients
Requires: gvnc%{?_isa} = %{version}-%{release}

%description -n gtk-vnc2
gtk-vnc is a VNC viewer widget for GTK3. It is built using coroutines allowing
it to be completely asynchronous while remaining single threaded.

%package -n gtk-vnc2-devel
Summary: Libraries, includes, etc. to compile with the gtk-vnc library
Requires: gtk-vnc2%{?_isa} = %{version}-%{release}
Requires: pkgconfig

%description -n gtk-vnc2-devel
gtk-vnc is a VNC viewer widget for GTK3.

Libraries, includes, etc. to compile with the gtk-vnc library.

%prep
%oreon_sha256
%autosetup -p1

%build
%oreon_meson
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
%oreon_filelist
python3 - %{_builddir}/%{name} << 'PY'
import sys
from pathlib import Path
base = sys.argv[1]
rules = [
    ('gvnc-tools', ('bin/gvnccapture', 'gvnccapture.1')),
    ('gvncpulse', ('libgvncpulse-1.0.so.', 'GVncPulse-1.0.typelib', 'vapi/gvncpulse-1.0')),
    ('gvncpulse-devel', ('libgvncpulse-1.0.so', 'gvncpulse-1.0', 'GVncPulse-1.0.gir')),
    ('gtk-vnc2', ('libgtk-vnc-2.0.so.', 'GtkVnc-2.0.typelib', 'vapi/gtk-vnc-2.0')),
    ('gtk-vnc2-devel', ('libgtk-vnc-2.0.so', 'gtk-vnc-2.0', 'GtkVnc-2.0.gir', '/doc/gtk-vnc')),
    ('gvnc', ('libgvnc-1.0.so.', 'GVnc-1.0.typelib', 'vapi/gvnc-1.0', '/locale/')),
    ('gvnc-devel', ('libgvnc-1.0.so', 'gvnc-1.0', 'GVnc-1.0.gir', '/doc/gvnc')),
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


%files -n gvnc-tools -f %{_builddir}/%{name}-gvnc-tools.files

%files -n gvncpulse -f %{_builddir}/%{name}-gvncpulse.files
%license COPYING.LIB

%files -n gvncpulse-devel -f %{_builddir}/%{name}-gvncpulse-devel.files

%files -n gtk-vnc2 -f %{_builddir}/%{name}-gtk-vnc2.files
%license COPYING.LIB

%files -n gtk-vnc2-devel -f %{_builddir}/%{name}-gtk-vnc2-devel.files

%files -n gvnc-devel -f %{_builddir}/%{name}-gvnc-devel.files

%files -n gvnc -f %{_builddir}/%{name}-gvnc.files
%license COPYING.LIB
%doc AUTHORS ChangeLog ChangeLog-old NEWS README
