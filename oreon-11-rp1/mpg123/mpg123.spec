# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash e96ff1978a60511fa2e23c06bcd056d81f57e2a11de7d3dcbbaca71975fcb0ad
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

%global out out123
%global fmt fmt123
%global syn syn123

Name: mpg123
Version: 1.34.1
Release:        %{autorelease}

Summary: Real time MPEG 1.0/2.0/2.5 audio player/decoder for layers 1, 2 and 3
License: GPL-2.0-or-later
URL: https://mpg123.org

Source0: %{url}/download/%{name}-%{version}.tar.bz2

BuildRequires: oreon-rpm-macros
BuildRequires: clang
BuildRequires: gcc
BuildRequires: autoconf
BuildRequires: automake
BuildRequires: libtool
BuildRequires: make
BuildRequires: pkgconfig(alsa)

Requires: %{name}-libs%{?_isa} = %{?epoch:%{epoch}:}%{version}-%{release}

%global enable_pulse 1
%if %{with bootstrap}
%global enable_jack 0
%global enable_portaudio 0
%global enable_pulse 0
%endif

%global _summary %{summary}

%global _description \
Real time MPEG 1.0/2.0/2.5 audio player/decoder for layers 1, 2 and 3 (most \
commonly MPEG 1.0 layer 3 aka MP3), as well as re-usable decoding and output \
libraries.

%description %{_description}

%if 0%{?enable_pulse}
%package plugins-pulseaudio
Summary: Pulseaudio output plug-in for %{name}
BuildRequires: pkgconfig(libpulse-simple)
Requires: %{name}%{?_isa} = %{?epoch:%{epoch}:}%{version}-%{release}
Supplements: (mpg123%{?_isa} and pulseaudio%{?_isa})

%description plugins-pulseaudio %{_description}

Pulseaudio output plug-in.
%endif

%if 0%{?enable_jack}
%package plugins-jack
Summary: JACK output plug-in for %{name}
BuildRequires: pkgconfig(jack)
Requires: %{name}%{?_isa} = %{?epoch:%{epoch}:}%{version}-%{release}
Supplements: (mpg123%{?_isa} and jack-audio-connection-kit%{?_isa})
Obsoletes: %{name}-plugins-extras < 1.23.4-1

%description plugins-jack %{_description}

JACK output plug-in.
%endif

%if 0%{?enable_portaudio}
%package plugins-portaudio
Summary: PortAudio output plug-in for %{name}
BuildRequires: pkgconfig(portaudio-2.0)
Requires: %{name}%{?_isa} = %{?epoch:%{epoch}:}%{version}-%{release}
Supplements: (mpg123%{?_isa} and portaudio%{?_isa})

%description plugins-portaudio %{_description}

PortAudio output plug-in.
%endif

%package libs
Summary: %{_summary}
Provides: lib%{name} = %{?epoch:%{epoch}:}%{version}-%{release}
Provides: lib%{name}%{?_isa} = %{?epoch:%{epoch}:}%{version}-%{release}
Obsoletes: lib%{name} < 1.23.4-1

%description libs %{_description}

%package devel
Summary: %{_summary}
BuildRequires: /usr/bin/doxygen
Requires: %{name}-libs%{?_isa} = %{?epoch:%{epoch}:}%{version}-%{release}
Provides: lib%{name}-devel = %{?epoch:%{epoch}:}%{version}-%{release}
Provides: lib%{name}-devel%{?_isa} = %{?epoch:%{epoch}:}%{version}-%{release}
Obsoletes: lib%{name}-devel < 1.23.4-1
Obsoletes: %{name}-libs-devel < 1.23.8-3

%description devel %{_description}

Development files for decoding and output libraries.

%prep
%oreon_sha256
%autosetup -p1

%build
autoreconf -vfi
%configure --enable-modules=yes --with-default-audio=alsa \
  --with-audio=alsa,oss%[0%{?enable_pulse} ? ",pulse" : ""]%[0%{?enable_jack} ? ",jack" : ""]%[0%{?enable_portaudio} ? ",portaudio" : ""]
%make_build
pushd doc
  doxygen doxygen.conf
popd

%install
%make_install
rm %{buildroot}%{_libdir}/*.la
%oreon_autosplit \
  opt:plugins-pulseaudio:%{_libdir}/%{name}/output_pulse.* \
  opt:plugins-jack:%{_libdir}/%{name}/output_jack.* \
  opt:plugins-portaudio:%{_libdir}/%{name}/output_portaudio.* \
  libs:%{_libdir}/lib*.so.*

%check
%make_build check

%oreon_files
%doc doc/README.remote
%dir %{_libdir}/%{name}/

%if 0%{?enable_pulse}
%oreon_files plugins-pulseaudio
%endif

%if 0%{?enable_jack}
%oreon_files plugins-jack
%endif

%if 0%{?enable_portaudio}
%oreon_files plugins-portaudio
%endif

%oreon_files libs
%license COPYING
%doc NEWS

%oreon_files devel
%doc NEWS.lib%{name} doc/html doc/examples doc/BENCHMARKING doc/README.gain


%changelog
%autochangelog
