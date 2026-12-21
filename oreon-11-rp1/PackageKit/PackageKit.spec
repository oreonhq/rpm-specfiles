# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 46ebdecfe6195c0e0a34501fbf4c34c833bc7003ccb080190b16b61739cd08a7
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: PackageKit
Version: 1.4.1
Release: 1%{?dist}
Summary: Package management service
License: GPL-2.0-or-later AND LGPL-2.1-or-later AND FSFAP
URL: https://github.com/PackageKit/PackageKit
Source0: https://github.com/PackageKit/PackageKit/archive/refs/tags/v%{version}.tar.gz
Patch0: PackageKit-dnf5-honour-cancelling-a-transaction.patch

Requires: PackageKit-glib%{?_isa} = %{version}-%{release}
Requires: shared-mime-info
Requires: systemd
Requires: polkit
Requires: libdnf5-plugin-appstream%{?_isa}

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: patchelf
BuildRequires: gcc-c++
BuildRequires: gettext
BuildRequires: bash-completion
BuildRequires: docbook-utils
BuildRequires: docbook5-style-xsl
BuildRequires: gtk-doc
BuildRequires: libappstream-glib
BuildRequires: libxslt
BuildRequires: systemd-rpm-macros
BuildRequires: vala
BuildRequires: xmlto
BuildRequires: pkgconfig(fontconfig)
BuildRequires: pkgconfig(gstreamer-1.0)
BuildRequires: pkgconfig(gstreamer-plugins-base-1.0)
BuildRequires: pkgconfig(gtk+-3.0)
BuildRequires: pkgconfig(pangoft2)
BuildRequires: pkgconfig(ply-boot-client)
BuildRequires: pkgconfig(glib-2.0) >= 2.76
BuildRequires: pkgconfig(gio-2.0)
BuildRequires: pkgconfig(gio-unix-2.0)
BuildRequires: pkgconfig(gmodule-2.0)
BuildRequires: pkgconfig(gobject-2.0)
BuildRequires: pkgconfig(libdnf5) >= 5.4.3.0
BuildRequires: pkgconfig(sdbus-c++)
BuildRequires: pkgconfig(rpm) >= 4.20
BuildRequires: pkgconfig(jansson) >= 2.8
BuildRequires: pkgconfig(sqlite3)
BuildRequires: pkgconfig(polkit-gobject-1) >= 0.114
BuildRequires: pkgconfig(libsystemd) >= 213
BuildRequires: pkgconfig(systemd)
BuildRequires: pkgconfig(gobject-introspection-1.0)
%endif

%description
PackageKit is a D-Bus abstraction layer that allows the session user
to manage packages in a secure way using a cross-distro,
cross-architecture API.

%package glib
Summary: GLib libraries for accessing PackageKit
Requires: dbus

%description glib
GLib libraries for accessing PackageKit.

%package cron
Summary: Cron job and related utilities for PackageKit
Requires: crontabs
Requires: PackageKit%{?_isa} = %{version}-%{release}

%description cron
Crontab and utilities for running PackageKit as a cron job.

%package devel
Summary: Libraries and headers for PackageKit
Requires: PackageKit-glib-devel%{?_isa} = %{version}-%{release}
Requires: PackageKit-gtk3-module%{?_isa} = %{version}-%{release}
Requires: PackageKit-gstreamer-plugin%{?_isa} = %{version}-%{release}

%description devel
Headers and libraries for PackageKit.

%package glib-devel
Summary: GLib Libraries and headers for PackageKit
Requires: PackageKit-glib%{?_isa} = %{version}-%{release}
Requires: dbus-devel%{?_isa}
Requires: sqlite-devel%{?_isa}

%description glib-devel
GLib headers and libraries for PackageKit.

%package gstreamer-plugin
Summary: Install GStreamer codecs using PackageKit
Requires: PackageKit-glib%{?_isa} = %{version}-%{release}

%description gstreamer-plugin
The PackageKit GStreamer plugin allows any Gstreamer application to install
codecs from configured repositories using PackageKit.

%package gtk3-module
Summary: Install fonts automatically using PackageKit
Requires: pango
Requires: PackageKit-glib%{?_isa} = %{version}-%{release}

%description gtk3-module
The PackageKit GTK3+ module allows any Pango application to install
fonts from configured repositories using PackageKit.

%package command-not-found
Summary: Ask the user to install command line programs automatically
Requires: bash
Requires: PackageKit = %{version}-%{release}
Requires: PackageKit-glib%{?_isa} = %{version}-%{release}

%description command-not-found
A simple helper that offers to install new packages on the command line
using PackageKit.

%prep
%oreon_sha256
%autosetup -n PackageKit-%{version} -p1

%build
%oreon_meson -Dgtk_doc=true -Dpython_backend=false -Dpackaging_backend=dnf5 -Dlegacy_tools=true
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
mkdir -p %{buildroot}%{_localstatedir}/cache/PackageKit
mkdir -p %{buildroot}%{_localstatedir}/lib/PackageKit
ln -s pk-gstreamer-install %{buildroot}%{_libexecdir}/gst-install-plugins-helper
%oreon_filelist_devel
python3 - %{_builddir}/%{name} << 'PY'
import sys
from pathlib import Path
base = sys.argv[1]
rules = [
    ('glib', ('libpackagekit-glib2.so.', 'PackageKitGlib-1.0.typelib')),
    ('cron', ('/cron.daily/', 'packagekit-background')),
    ('gstreamer-plugin', ('pk-gstreamer-install', 'gst-install-plugins-helper')),
    ('gtk3-module', ('/gtk-3.0/modules/', '/gtk-modules/')),
    ('command-not-found', ('/profile.d/', 'pk-command-not-found', 'CommandNotFound.conf')),
]
names = [n for n, _ in rules]
out = {n: [] for n in names}
out['main'] = []
out['glib-devel'] = []
for suffix in ('.files', '-devel.files'):
    for line in Path(base + suffix).read_text().splitlines():
        item = line.split()[-1] if line else ''
        dest = 'glib-devel' if suffix == '-devel.files' or any(x in item for x in ('/share/gir-1.0/', '/share/gtk-doc/', '/share/vala/')) else 'main'
        for name, needles in rules:
            if any(n in item for n in needles):
                dest = name
                break
        if item.startswith('/etc/') and not line.startswith('%'):
            line = '%config(noreplace) ' + line
        out[dest].append(line)
for key, lines in out.items():
    fname = base + ('.files' if key == 'main' else '-' + key + '.files')
    Path(fname).write_text('\n'.join(lines) + ('\n' if lines else ''))
PY

%files -f %{_builddir}/%{name}.files
%license COPYING
%doc README.md AUTHORS NEWS
%dir %{_sysconfdir}/PackageKit
%dir %{_datadir}/PackageKit
%dir %{_localstatedir}/lib/PackageKit
%dir %{_localstatedir}/cache/PackageKit
%dir %{_libdir}/packagekit-backend
%ghost %verify(not md5 size mtime) %attr(0644,-,-) %{_localstatedir}/lib/PackageKit/transactions.db

%files glib -f %{_builddir}/%{name}-glib.files

%files cron -f %{_builddir}/%{name}-cron.files

%files gstreamer-plugin -f %{_builddir}/%{name}-gstreamer-plugin.files

%files gtk3-module -f %{_builddir}/%{name}-gtk3-module.files

%files command-not-found -f %{_builddir}/%{name}-command-not-found.files

%files devel

%files glib-devel -f %{_builddir}/%{name}-glib-devel.files
