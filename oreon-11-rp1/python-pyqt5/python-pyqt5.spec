# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash fda45743ebb4a27b4b1a51c6d8ef455c4c1b5d610c90d2934c7802b5c1557c52
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap
%global _lto_cflags %{nil}

Name:           python-pyqt5
Version:        5.15.11
Release:        1%{?dist}
Summary:        Python bindings for Qt5
License:        GPL-3.0-only
URL:            https://www.riverbankcomputing.com/software/pyqt/
Source0:        https://files.pythonhosted.org/packages/source/P/PyQt5/PyQt5-%{version}.tar.gz
Patch0:         python-pyqt5-5.15.11-pyweakref.patch

BuildRequires:  oreon-rpm-macros
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  make
BuildRequires:  python3-devel
BuildRequires:  python3-dbus
BuildRequires:  dbus-python-devel
BuildRequires:  python3-pyqt-builder >= 1.20
BuildRequires:  python3-sip >= 6.17
BuildRequires:  python3-pyqt5-sip
BuildRequires:  qt5-qtbase-devel
BuildRequires:  qt5-qtx11extras-devel
BuildRequires:  qt5-qtconnectivity-devel
BuildRequires:  qt5-qtdeclarative-devel
BuildRequires:  qt5-qtlocation-devel
BuildRequires:  qt5-qtmultimedia-devel
BuildRequires:  qt5-qtremoteobjects-devel
BuildRequires:  qt5-qtsensors-devel
BuildRequires:  qt5-qtserialport-devel
BuildRequires:  qt5-qtspeech-devel
BuildRequires:  qt5-qtsvg-devel
BuildRequires:  qt5-qttools-devel
BuildRequires:  qt5-qtwebchannel-devel
BuildRequires:  qt5-qtwebkit-devel
BuildRequires:  qt5-qtwebsockets-devel
BuildRequires:  qt5-qtxmlpatterns-devel

%description
PyQt5 is a set of Python bindings for the Qt5 application framework.

%package -n python3-pyqt5-base
Summary:        Python bindings for the Qt5 base modules
Provides:       python3-qt5-base = %{version}-%{release}
Provides:       python3-qt5-base%{?_isa} = %{version}-%{release}
Provides:       python3-PyQt5-base = %{version}-%{release}
Requires:       python3-pyqt5-sip
Requires:       python3-dbus

%description -n python3-pyqt5-base
Python bindings for the Qt5 base modules: QtCore, QtDBus, QtGui, QtNetwork,
QtOpenGL, QtPrintSupport, QtSql, QtTest, QtWidgets, QtX11Extras and QtXml.

%package -n python3-pyqt5
Summary:        Python bindings for the Qt5 modules
Requires:       python3-pyqt5-base%{?_isa} = %{version}-%{release}
Requires:       python3-pyqt5-webkit%{?_isa} = %{version}-%{release}
Provides:       python3-qt5 = %{version}-%{release}
Provides:       python3-PyQt5 = %{version}-%{release}

%description -n python3-pyqt5
Python bindings for the Qt5 modules beyond the base set: QtBluetooth,
QtDesigner, QtHelp, QtLocation, QtMultimedia, QtNfc, QtPositioning, QtQml,
QtQuick, QtRemoteObjects, QtSensors, QtSerialPort, QtSvg, QtTextToSpeech,
QtWebChannel, QtWebSockets and QtXmlPatterns.

%package -n python3-pyqt5-webkit
Summary:        Python bindings for Qt5 WebKit
Requires:       python3-pyqt5-base%{?_isa} = %{version}-%{release}

%description -n python3-pyqt5-webkit
Python bindings for QtWebKit and QtWebKitWidgets.

%package -n python3-pyqt5-devel
Summary:        Development files for python3-pyqt5-base
Requires:       python3-pyqt5-base%{?_isa} = %{version}-%{release}
Requires:       qt5-qtbase-devel
Provides:       python3-qt5-devel = %{version}-%{release}

%description -n python3-pyqt5-devel
Files needed to build other bindings for C++ classes that inherit from any of
the Qt5 classes.

%prep
%oreon_sha256
%autosetup -p1 -n PyQt5-%{version}

%build
export PATH=%{_qt5_bindir}:$PATH
sip-build \
    --no-make \
    --confirm-license \
    --qmake=%{_qt5_bindir}/qmake \
    --dbus=%{_includedir}/dbus-1.0
find . -name Makefile | xargs sed -i -e 's,-flto,-fno-lto,g'
%make_build -C build

%install
export PATH=%{_qt5_bindir}:$PATH
%make_install INSTALL_ROOT=%{buildroot} -C build
rm -rf %{buildroot}%{python3_sitearch}/PyQt5/uic/port_v2
find %{buildroot}%{python3_sitearch}/PyQt5 -name '*.so' -exec chmod a+rx {} +
%oreon_autosplit \
  'python3-pyqt5-devel:%{python3_sitearch}/PyQt5/bindings/*' \
  'python3-pyqt5-webkit:%{python3_sitearch}/PyQt5/QtWebKit*' \
  'python3-pyqt5:%{python3_sitearch}/PyQt5/Qt.*' \
  'python3-pyqt5:%{python3_sitearch}/PyQt5/QtBluetooth.*' \
  'python3-pyqt5:%{python3_sitearch}/PyQt5/QtDesigner.*' \
  'python3-pyqt5:%{python3_sitearch}/PyQt5/QtHelp.*' \
  'python3-pyqt5:%{python3_sitearch}/PyQt5/QtLocation.*' \
  'python3-pyqt5:%{python3_sitearch}/PyQt5/QtMultimedia.*' \
  'python3-pyqt5:%{python3_sitearch}/PyQt5/QtMultimediaWidgets.*' \
  'python3-pyqt5:%{python3_sitearch}/PyQt5/QtNfc.*' \
  'python3-pyqt5:%{python3_sitearch}/PyQt5/QtPositioning.*' \
  'python3-pyqt5:%{python3_sitearch}/PyQt5/QtQml.*' \
  'python3-pyqt5:%{python3_sitearch}/PyQt5/QtQuick.*' \
  'python3-pyqt5:%{python3_sitearch}/PyQt5/QtQuickWidgets.*' \
  'python3-pyqt5:%{python3_sitearch}/PyQt5/QtRemoteObjects.*' \
  'python3-pyqt5:%{python3_sitearch}/PyQt5/QtSensors.*' \
  'python3-pyqt5:%{python3_sitearch}/PyQt5/QtSerialPort.*' \
  'python3-pyqt5:%{python3_sitearch}/PyQt5/QtSvg.*' \
  'python3-pyqt5:%{python3_sitearch}/PyQt5/QtTextToSpeech.*' \
  'python3-pyqt5:%{python3_sitearch}/PyQt5/QtWebChannel.*' \
  'python3-pyqt5:%{python3_sitearch}/PyQt5/QtWebSockets.*' \
  'python3-pyqt5:%{python3_sitearch}/PyQt5/QtXmlPatterns.*' \
  'python3-pyqt5:%{_qt5_plugindir}/*' \
  'python3-pyqt5-base:%{python3_sitearch}/*' \
  'python3-pyqt5-base:%{_bindir}/*' \
  'python3-pyqt5-base:%{_datadir}/*'

%oreon_files -n python3-pyqt5-base
%license LICENSE
%doc NEWS

%oreon_files -n python3-pyqt5

%oreon_files -n python3-pyqt5-webkit

%oreon_files -n python3-pyqt5-devel

%changelog
%autochangelog
