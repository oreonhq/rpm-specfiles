# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 250a9a213551795f7f11ea44ae1013a1a9ee2dbb910dc2616a954797bd0e272f
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           lv2
Version:        1.18.10
Release:        1%{?dist}
Summary:        Audio Plugin Standard

License:        ISC
URL:            https://lv2plug.in
Source0:        https://github.com/lv2/lv2/archive/refs/tags/v%{version}.tar.gz#/lv2-%{version}.tar.gz
Patch0:         %{name}-no-gtk2.patch

BuildRequires: oreon-rpm-macros
BuildRequires: clang
BuildRequires: gcc-c++
BuildRequires:  asciidoc
Buildrequires:  cairo-devel >= 1.8.10
BuildRequires:  doxygen
BuildRequires:  graphviz
%if !%{with bootstrap}
BuildRequires:  libsndfile-devel
%endif
BuildRequires:  meson
%if !%{with bootstrap}
BuildRequires:  pkgconfig(samplerate)
%endif
BuildRequires:  python3-pygments
%if !%{with bootstrap}
Buildrequires:  python3-rdflib
%endif
Buildrequires:  python3-markdown
Buildrequires:  python3-lxml

%description
LV2 is a standard for plugins and matching host applications, mainly
targeted at audio processing and generation.  

There are a large number of open source and free software synthesis
packages in use or development at this time. This API ('LV2') attempts
to give programmers the ability to write simple 'plugin' audio
processors in C/C++ and link them dynamically ('plug') into a range of
these packages ('hosts').  It should be possible for any host and any
plugin to communicate completely through this interface.

LV2 is a successor to LADSPA, created to address the limitations of
LADSPA which many hosts have outgrown.

%package        devel
Summary:        API for the LV2 Audio Plugin Standard

Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       python3-rdflib
Requires:       python3-markdown

%description    devel
lv2-devel contains the lv2.h header file and headers for all of the
LV2 specification extensions and bundles.

Definitive technical documentation on LV2 plug-ins for both the host
and plug-in is contained within copious comments within the lv2.h
header file.

%if !%{with bootstrap}
%package        doc
Summary:        Documentation for the LV2 Audio Plugin Standard
BuildArch:      noarch

%description    doc
Documentation for the LV2 plugin API.

%endif

%package        example-plugins
Summary:        Examples of the LV2 Audio Plugin Standard
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    example-plugins
Example plugins for the LV2 Audio Plugin Standard.

%prep
%oreon_sha256
%autosetup -p1
sed -i '1s|^#!.*|#!%{__python3}|' lv2specgen/lv2specgen.py

%build
%meson \
%if !%{with bootstrap}
  -D docs=enabled \
%else
  -D docs=disabled \
%endif
  -D old_headers=true \
  -D tests=disabled

%meson_build

%install
%meson_install

rm -fr %{buildroot}%{_docdir}/%{name}

%files
%license COPYING
%doc NEWS README.md
%dir %{_libdir}/%{name}/
%{_libdir}/%{name}/atom.lv2
%{_libdir}/%{name}/buf-size.lv2
%{_libdir}/%{name}/core.lv2
%{_libdir}/%{name}/data-access.lv2
%{_libdir}/%{name}/dynmanifest.lv2
%{_libdir}/%{name}/event.lv2
%{_libdir}/%{name}/instance-access.lv2
%{_libdir}/%{name}/log.lv2
%{_libdir}/%{name}/midi.lv2
%{_libdir}/%{name}/morph.lv2
%{_libdir}/%{name}/options.lv2
%{_libdir}/%{name}/parameters.lv2
%{_libdir}/%{name}/patch.lv2
%{_libdir}/%{name}/port-groups.lv2
%{_libdir}/%{name}/port-props.lv2
%{_libdir}/%{name}/presets.lv2
%{_libdir}/%{name}/resize-port.lv2
%{_libdir}/%{name}/schemas.lv2
%{_libdir}/%{name}/state.lv2
%{_libdir}/%{name}/time.lv2
%{_libdir}/%{name}/ui.lv2
%{_libdir}/%{name}/units.lv2
%{_libdir}/%{name}/uri-map.lv2
%{_libdir}/%{name}/urid.lv2
%{_libdir}/%{name}/worker.lv2

%files devel
%if !%{with bootstrap}
%{_bindir}/lv2specgen.py
%{_datadir}/lv2specgen
%endif
%{_bindir}/lv2_validate
%{_includedir}/%{name}/
%{_libdir}/pkgconfig/%{name}.pc
%{_includedir}/lv2.h

%files example-plugins
%{_libdir}/%{name}/eg-amp.lv2
%{_libdir}/%{name}/eg-fifths.lv2
%{_libdir}/%{name}/eg-metro.lv2
%{_libdir}/%{name}/eg-midigate.lv2
%{_libdir}/%{name}/eg-params.lv2

%if !%{with bootstrap}
%files doc
%doc %{_vpath_builddir}/doc/*

%endif

%changelog
%autochangelog
