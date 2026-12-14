# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash f121ac6e4a2f96ac289619bcfc37f64e68362f24a346553f5d6c42efa4228a4d
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap
%global _lto_cflags %{nil}

Name:           python-pyqtwebengine
Version:        5.15.7
Release:        1%{?dist}
Summary:        Python bindings for the Qt5 WebEngine framework
License:        GPL-3.0-only
URL:            https://www.riverbankcomputing.com/software/pyqtwebengine/
Source0:        https://files.pythonhosted.org/packages/source/P/PyQtWebEngine/PyQtWebEngine-%{version}.tar.gz

BuildRequires:  oreon-rpm-macros
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  make
BuildRequires:  python3-devel
BuildRequires:  python3-pyqt-builder >= 1.9
BuildRequires:  python3-sip >= 6.8
BuildRequires:  python3-pyqt5-sip
BuildRequires:  python3-pyqt5-devel
BuildRequires:  qt5-qtbase-devel
BuildRequires:  qt5-qtdeclarative-devel
BuildRequires:  qt5-qtwebchannel-devel
BuildRequires:  qt5-qtwebengine-devel

%description
PyQtWebEngine is a set of Python bindings for the Qt5 WebEngine framework.

%package -n python3-pyqtwebengine
Summary:        Python bindings for the Qt5 WebEngine framework
Provides:       python3-qt5-webengine = %{version}-%{release}
Provides:       python3-PyQtWebEngine = %{version}-%{release}
Requires:       python3-pyqt5-base%{?_isa}

%description -n python3-pyqtwebengine
Python bindings for QtWebEngine and QtWebEngineCore.

%package -n python3-pyqtwebengine-widgets
Summary:        Python bindings for the Qt5 WebEngine widgets
Requires:       python3-pyqtwebengine%{?_isa} = %{version}-%{release}

%description -n python3-pyqtwebengine-widgets
Python bindings for QtWebEngineWidgets.

%package -n python3-pyqtwebengine-devel
Summary:        Development files for python3-pyqtwebengine
Requires:       python3-pyqtwebengine%{?_isa} = %{version}-%{release}
Requires:       python3-pyqt5-devel%{?_isa}
Requires:       qt5-qtwebengine-devel
Requires:       qt5-qttools

%description -n python3-pyqtwebengine-devel
Files needed to build other bindings for C++ classes that inherit from any of
the Qt5 WebEngine classes.

%prep
%oreon_sha256
%autosetup -p1 -n PyQtWebEngine-%{version}

%build
export PATH=%{_qt5_bindir}:$PATH
sip-build \
    --no-make \
    --qmake=%{_qt5_bindir}/qmake
find . -name Makefile | xargs sed -i -e 's,-flto,-fno-lto,g'
%make_build -C build

%install
export PATH=%{_qt5_bindir}:$PATH
%make_install INSTALL_ROOT=%{buildroot} -C build
find %{buildroot}%{python3_sitearch}/PyQt5 -name '*.so' -exec chmod a+rx {} +
%oreon_autosplit \
  'python3-pyqtwebengine-devel:%{python3_sitearch}/PyQt5/bindings/*' \
  'python3-pyqtwebengine-widgets:%{python3_sitearch}/PyQt5/QtWebEngineWidgets.*' \
  'python3-pyqtwebengine:%{python3_sitearch}/*'

%oreon_files -n python3-pyqtwebengine
%license LICENSE
%doc NEWS

%oreon_files -n python3-pyqtwebengine-widgets

%oreon_files -n python3-pyqtwebengine-devel

%changelog
%autochangelog
