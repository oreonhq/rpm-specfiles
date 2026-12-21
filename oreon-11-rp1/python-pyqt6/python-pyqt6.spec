# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 17bb18b3ae953ab54b23026291ecea2579b028597b56c281a752c8ed66dd1a58
%global source1_hash 2aa293bacba88b77f2ac4ff1facf02720eaf8bca6688fadc08d86bdf9e88fb39
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Summary: PyQt6 is Python bindings for Qt6
Name:    python-pyqt6
Version: 6.12.1
Release: 1%{?dist}
License: gpl-3.0-only
Url:     http://www.riverbankcomputing.com/software/pyqt/
Source0: https://pypi.python.org/packages/source/P/PyQt6/pyqt6-%{version}%{?snap:.%{snap}}.tar.gz
Source1: macros.pyqt6

Patch:   py315.patch

BuildRequires: oreon-rpm-macros
BuildRequires: qt6-rpm-macros
BuildRequires: clang
BuildRequires: gcc-c++
BuildRequires: make
BuildRequires: chrpath
BuildRequires: findutils
BuildRequires: cmake
BuildRequires: pkgconfig(dbus-1)
BuildRequires: pkgconfig(dbus-python)
BuildRequires: pkgconfig(libpulse-mainloop-glib)

BuildRequires: cmake(Qt6Core)
BuildRequires: cmake(Qt6Bluetooth)
BuildRequires: cmake(Qt6DBus)
BuildRequires: cmake(Qt6Designer)
BuildRequires: cmake(Qt6Gui)
BuildRequires: cmake(Qt6Multimedia)
BuildRequires: cmake(Qt6Nfc)
BuildRequires: cmake(Qt6Network)
BuildRequires: cmake(Qt6OpenGL)
BuildRequires: cmake(Qt6Positioning)
BuildRequires: cmake(Qt6Quick)
BuildRequires: cmake(Qt6QuickWidgets)
BuildRequires: cmake(Qt6Sensors)
BuildRequires: cmake(Qt6SerialPort)
BuildRequires: cmake(Qt6Sql)
BuildRequires: cmake(Qt6Svg)
BuildRequires: cmake(Qt6Test)
BuildRequires: cmake(Qt6TextToSpeech)
BuildRequires: cmake(Qt6Xml)
BuildRequires: cmake(Qt6WebChannel)
BuildRequires: cmake(Qt6WebSockets)
BuildRequires: cmake(Qt6Quick3D)
BuildRequires: cmake(Qt6Quick3DRuntimeRender)
BuildRequires: cmake(Qt6RemoteObjects)

BuildRequires: python%{python3_pkgversion}-devel
BuildRequires: python%{python3_pkgversion}
BuildRequires: python%{python3_pkgversion}-dbus
BuildRequires: %{py3_dist PyQt-builder} >= 1.1.0
BuildRequires: %{py3_dist sip}

%description
%{summary}.

%global __provides_exclude_from ^(%{_qt6_plugindir}/.*\\.so)$

%package rpm-macros
Summary: RPM macros %{name}
BuildArch: noarch
%description rpm-macros
%{summary}.

%package -n python%{python3_pkgversion}-pyqt6
Summary: Python 3 bindings for Qt6
Provides: PyQt6 = %{version}-%{release}
Provides: PyQt6%{?_isa} = %{version}-%{release}
Provides: python%{python3_pkgversion}-PyQt6 = %{version}-%{release}
Provides: python%{python3_pkgversion}-PyQt6%{?_isa} = %{version}-%{release}
Requires: python%{python3_pkgversion}-pyqt6-base%{?_isa} = %{version}-%{release}
%{?py_provides:%py_provides python%{python3_pkgversion}-pyqt6}

%description -n python%{python3_pkgversion}-pyqt6
%{summary}.

%package -n python%{python3_pkgversion}-pyqt6-base
Summary: Python 3 bindings for Qt6 base
%{?_qt6:Requires: %{_qt6}%{?_isa} = %{_qt6_version}}
Provides: python%{python3_pkgversion}-PyQt6-base = %{version}-%{release}
Provides: python%{python3_pkgversion}-PyQt6-base%{?_isa} = %{version}-%{release}
Requires: %{name}-rpm-macros = %{version}-%{release}
Requires: python%{python3_pkgversion}-dbus
%{?py_provides:%py_provides python%{python3_pkgversion}-pyqt6-base}

%description -n python%{python3_pkgversion}-pyqt6-base
%{summary}.

%package -n python%{python3_pkgversion}-pyqt6-devel
Summary: Development files for python3-qt6
Requires: python%{python3_pkgversion}-pyqt6%{?_isa} = %{version}-%{release}
Requires: qt6-qtbase-devel
Provides: python%{python3_pkgversion}-PyQt6-devel = %{version}-%{release}
%{?py_provides:%py_provides python%{python3_pkgversion}-pyqt6-devel}

%description -n python%{python3_pkgversion}-pyqt6-devel
Files needed to build other bindings for C++ classes that inherit from any
of the Qt6 classes.

%package doc
Summary: Developer documentation for %{name}
Provides: PyQt6-doc = %{version}-%{release}
BuildArch: noarch
%description doc
%{summary}.

%prep
%oreon_sha256
echo '%{source1_hash}  %{SOURCE1}' | sha256sum -c -
%autosetup -n pyqt6-%{version}%{?snap:.%{snap}} -p1

%build

PATH=%{_qt6_bindir}:$PATH ; export PATH

sip-build \
  --no-make \
  --qt-shared \
  --confirm-license \
  --qmake=%{_qt6_qmake} \
  --api-dir=%{_qt6_datadir}/qsci/api/python \
  --verbose \
  --dbus=%{_includedir}/dbus-1.0/ \
  --pep484-pyi \
  --qmake-setting 'QMAKE_CFLAGS_RELEASE="%{build_cflags}"' \
  --qmake-setting 'QMAKE_CXXFLAGS_RELEASE="%{build_cxxflags} `pkg-config --cflags dbus-python` -DQT_NO_INT128 -std=c++17"' \
  --qmake-setting 'QMAKE_LFLAGS_RELEASE="%{build_ldflags}"'

%make_build -C build

%install

%make_install INSTALL_ROOT=%{buildroot} -C build
if [ "%{_prefix}" != "/usr" ]; then
  cp -ru %{buildroot}/usr/* %{buildroot}%{_prefix}/ || echo "Nothing to copy"
  rm -rf %{buildroot}/usr/*
fi

%py_byte_compile %{__python3} %{buildroot}%{python3_sitearch}/PyQt6

find %{buildroot} -type f -name '*.so' | xargs chmod a+rx

install -p -m644 -D %{SOURCE1} \
  %{buildroot}%{_rpmmacrodir}/macros.pyqt6
sed -i \
  -e "s|@@NAME@@|%{name}|g" \
  -e "s|@@EPOCH@@|%{?epoch}%{!?epoch:0}|g" \
  -e "s|@@VERSION@@|%{version}|g" \
  -e "s|@@EVR@@|%{?epoch:%{epoch:}}%{version}-%{release}|g" \
  %{buildroot}%{_rpmmacrodir}/macros.pyqt6

%oreon_autosplit \
  'rpm-macros:%{_rpmmacrodir}/*' \
  'doc:%{_qt6_datadir}/qsci/*' \
  'python%{python3_pkgversion}-pyqt6-devel:%{python3_sitearch}/PyQt6/bindings/*' \
  'python%{python3_pkgversion}-pyqt6:%{python3_sitearch}/PyQt6/QtBluetooth.*' \
  'python%{python3_pkgversion}-pyqt6:%{python3_sitearch}/PyQt6/QtDesigner.*' \
  'python%{python3_pkgversion}-pyqt6:%{python3_sitearch}/PyQt6/QtHelp.*' \
  'python%{python3_pkgversion}-pyqt6:%{python3_sitearch}/PyQt6/QtMultimedia.*' \
  'python%{python3_pkgversion}-pyqt6:%{python3_sitearch}/PyQt6/QtMultimediaWidgets.*' \
  'python%{python3_pkgversion}-pyqt6:%{python3_sitearch}/PyQt6/QtNfc.*' \
  'python%{python3_pkgversion}-pyqt6:%{python3_sitearch}/PyQt6/QtOpenGLWidgets.*' \
  'python%{python3_pkgversion}-pyqt6:%{python3_sitearch}/PyQt6/QtPositioning.*' \
  'python%{python3_pkgversion}-pyqt6:%{python3_sitearch}/PyQt6/QtQml.*' \
  'python%{python3_pkgversion}-pyqt6:%{python3_sitearch}/PyQt6/QtQuick.*' \
  'python%{python3_pkgversion}-pyqt6:%{python3_sitearch}/PyQt6/QtQuick3D.*' \
  'python%{python3_pkgversion}-pyqt6:%{python3_sitearch}/PyQt6/QtQuickControls2.*' \
  'python%{python3_pkgversion}-pyqt6:%{python3_sitearch}/PyQt6/QtQuickWidgets.*' \
  'python%{python3_pkgversion}-pyqt6:%{python3_sitearch}/PyQt6/QtRemoteObjects.*' \
  'python%{python3_pkgversion}-pyqt6:%{python3_sitearch}/PyQt6/QtSensors.*' \
  'python%{python3_pkgversion}-pyqt6:%{python3_sitearch}/PyQt6/QtSerialPort.*' \
  'python%{python3_pkgversion}-pyqt6:%{python3_sitearch}/PyQt6/QtSpatialAudio.*' \
  'python%{python3_pkgversion}-pyqt6:%{python3_sitearch}/PyQt6/QtSvg.*' \
  'python%{python3_pkgversion}-pyqt6:%{python3_sitearch}/PyQt6/QtSvgWidgets.*' \
  'python%{python3_pkgversion}-pyqt6:%{python3_sitearch}/PyQt6/QtTextToSpeech.*' \
  'python%{python3_pkgversion}-pyqt6:%{python3_sitearch}/PyQt6/QtWebChannel.*' \
  'python%{python3_pkgversion}-pyqt6:%{python3_sitearch}/PyQt6/QtWebSockets.*' \
  'python%{python3_pkgversion}-pyqt6-base:%{python3_sitearch}/*' \
  'python%{python3_pkgversion}-pyqt6-base:%{_qt6_plugindir}/*' \
  'python%{python3_pkgversion}-pyqt6-base:%{_bindir}/*'

%oreon_files rpm-macros

%oreon_files -n python%{python3_pkgversion}-pyqt6

%oreon_files -n python%{python3_pkgversion}-pyqt6-base
%doc NEWS
%license LICENSE

%oreon_files -n python%{python3_pkgversion}-pyqt6-devel

%oreon_files doc
%doc examples/

%changelog
%autochangelog
