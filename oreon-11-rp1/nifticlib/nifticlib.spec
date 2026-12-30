# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 868b611b5f8a3a73809436c9072db50db4975615905f0bd5fb7b1432e6d24b37
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

%bcond tests 1

Name:           nifticlib
Version:        3.0.1
Release:        1%{?dist}
Summary:        A set of i/o libraries for reading and writing files in the nifti-1 data format

License:        LicenseRef-Oreon-Public-Domain
URL:            https://github.com/NIFTI-Imaging/nifti_clib/
Source0:        https://github.com/NIFTI-Imaging/nifti_clib/archive/refs/tags/v%{version}.tar.gz
Source1:        https://github.com/NIFTI-Imaging/nifti-test-data/archive/v3.0.2.tar.gz
Patch:          0001-dont-get-version-from-git.patch

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  doxygen
BuildRequires:  expat-devel
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  help2man
BuildRequires:  patch
BuildRequires:  zlib-devel

%description
Nifticlib is a set of C i/o libraries for reading and writing files in
the nifti-1 data format. nifti-1 is a binary file format for storing
medical image data, e.g. magnetic resonance image (MRI) and functional
MRI (fMRI) brain images.

%package devel
Summary:        Libraries and header files for nifticlib development
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description devel
The nifticlib-devel package contains the header files and libraries
necessary for developing programs that make use of the nifticlib library.

%package docs
Summary:        Documentation for %{name}
Requires:       %{name} = %{version}-%{release}
BuildArch:      noarch

%description docs
The package contains documentation and example files for %{name}.

%prep
%oreon_sha256
%autosetup -p1 -n nifti_clib-%{version}
rm -fv ./real_easy/parent_project_demo/.gitignore

%build
%cmake \
    -DGIT_REPO_VERSION:STRING="%{version}" \
    -DBUILD_SHARED_LIBS=ON \
    -DNIFTI_BUILD_APPLICATIONS=ON \
    -DNIFTI_BUILD_TESTING=ON \
    -DNIFTI_INSTALL_NO_DOCS=OFF \
    -DBUILD_TESTING=ON \
    -DDOWNLOAD_TEST_DATA=OFF \
    -DUSE_NIFTI2_CODE=ON \
    -DUSE_CIFTI_CODE=ON \
    -DUSE_FSL_CODE=OFF \
    -DNIFTI_INSTALL_LIBRARY_DIR=%{_lib} \
    -DNIFTI_INSTALL_DOC_DIR=%{_docdir}/%{name}/ \
    -Dfetch_testing_data_SOURCE_DIR:PATH=%{_builddir}/nifti-test-data-3.0.2 \
    .
%cmake_build

%install
%cmake_install
pushd %{buildroot}%{_mandir}/man1/
chmod 0644 nifti*
rename "_manpage" "" nifti*
popd
%oreon_autosplit \
  docs:%{_docdir}/%{name}

%check
%if %{with tests}
pushd %{_builddir}/
tar -xf %{SOURCE1}
popd
export PATH=%{buildroot}%{_bindir}:$PATH
export LD_LIBRARY_PATH=%{buildroot}%{_libdir}:$LD_LIBRARY_PATH
%ctest --output-on-failure
%endif

%oreon_files
%doc README.md
%license LICENSE

%oreon_files devel

%oreon_files docs

%changelog
%autochangelog
