# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash cdcd1ba258178f7356d74170c9a81ba4eab6a5d55748bc402a5a2a6fe6be3510
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap
%bcond check %{?with_bootstrap:0}%{!?with_bootstrap:1}

%global srcname pillow
%global pypi_name pillow

Name:           python-%{srcname}
Version:        13.0.0
Release:        1%{?dist}
Summary:        Python Imaging Library (fork)
License:        MIT-CMU
URL:            https://python-pillow.org
Source0:        https://files.pythonhosted.org/packages/source/p/pillow/pillow-%{version}.tar.gz

%description
Python Imaging Library (fork).

%package -n python3-%{srcname}
Summary:        %{summary}
BuildRequires:  oreon-rpm-macros
BuildRequires:  clang
BuildRequires:  python3-devel
%if %{with check}
BuildRequires:  python3-pytest
%endif
BuildRequires:  freetype-devel
BuildRequires:  lcms2-devel
BuildRequires:  libavif-devel
BuildRequires:  libjpeg-turbo-devel
BuildRequires:  libtiff-devel
BuildRequires:  libwebp-devel
BuildRequires:  openjpeg-devel
BuildRequires:  pybind11-devel
BuildRequires:  zlib-devel
BuildRequires: /usr/bin/llvm-ar

%description -n python3-%{srcname}
Python Imaging Library (fork).

%prep
%oreon_sha256
%autosetup -n %{pypi_name}-%{version}

%generate_buildrequires
%pyproject_buildrequires

%build
%pyproject_wheel

%install
%pyproject_install
%pyproject_save_files -l '*' +auto

%if %{with check}
%check
%pytest Tests
%endif

%files -n python3-%{srcname} -f %{pyproject_files}
%doc CHANGES.rst README.md

%changelog
%autochangelog
