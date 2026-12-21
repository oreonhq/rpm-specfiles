# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 3ede829ed8d842f6cd48fc7081d7a41001a56f1f38603f9d49bf3020d59a31ad
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           python-frozenlist
Version:        1.8.0
Release:        %{autorelease}
Summary:        A list-like structure which implements collections.abc.MutableSequence
License:        MIT
URL:            https://github.com/aio-libs/frozenlist
Source0:        %{pypi_source frozenlist}
Patch0:         frozenlist-build-in-place.patch

%global common_description %{expand:
A list-like structure which implements collections.abc.MutableSequence.
}

%description %{common_description}

%package -n python3-frozenlist
Summary:        %{summary}
BuildRequires: oreon-rpm-macros
BuildRequires:  pyproject-rpm-macros >= 1.24.0-13
BuildRequires:  python3-devel
BuildRequires:  clang
BuildRequires:  gcc
%global _find_debuginfo_dwz_opts %{nil}

%description -n python3-frozenlist %{common_description}

%prep
%oreon_sha256
%autosetup -n frozenlist-%{version} -p1

%generate_buildrequires
%pyproject_buildrequires

%build
export CFLAGS="%{build_cflags} -gdwarf-4"
export CXXFLAGS="%{build_cxxflags} -gdwarf-4"
%pyproject_wheel

%install
%pyproject_install
%pyproject_save_files -l frozenlist

%check
%pyproject_check_import -t

%files -n python3-frozenlist -f %{pyproject_files}
%doc CHANGES.rst README.rst

%changelog
%autochangelog
