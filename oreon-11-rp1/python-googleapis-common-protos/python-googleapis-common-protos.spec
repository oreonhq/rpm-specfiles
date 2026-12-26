# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 71db0e44a1d4c2dd024ebad44ca67129cc1e2892e4861df466764749d5ef8642
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

%bcond tests 1

Name:           python-googleapis-common-protos
Version:        1.76.0
Release:        %{autorelease}
Summary:        Common protobufs used in Google APIs

License:        Apache-2.0
URL:            https://github.com/googleapis/google-cloud-python
Source0:        %{pypi_source googleapis_common_protos}
BuildArch:      noarch
BuildRequires: oreon-rpm-macros
BuildRequires:  python3-devel
BuildRequires:  python3-protobuf

%if 0%{with tests}
BuildRequires:  python3dist(pytest)
%endif

%if %{without bootstrap}
BuildRequires:  python3dist(grpcio)
%endif

%global common_description %{expand:
%{summary}.}

%description %{common_description}

%package -n python3-googleapis-common-protos
Summary:        %{summary}

%description -n python3-googleapis-common-protos %{common_description}

%if %{without bootstrap}
%pyproject_extras_subpkg -n python3-googleapis-common-protos grpc
%endif

%prep
%oreon_sha256
%autosetup -p1 -n googleapis_common_protos-%{version}

%generate_buildrequires
%pyproject_buildrequires %{!?with_bootstrap:-x grpc}

%build
%pyproject_wheel

%install
%pyproject_install
%pyproject_save_files -l google

%check
%if %{with bootstrap}
%pyproject_check_import -e "google.longrunning.operations_grpc*" -e "google.longrunning.operations_pb2_grpc"
%else
%pyproject_check_import
%endif
%if %{with tests}
PYTHONUSERBASE=%{buildroot}%{_prefix} \
    %pytest tests/unit %{?with_bootstrap:--ignore=tests/unit/test_operations.py}
%endif

%files -n python3-googleapis-common-protos -f %{pyproject_files}
%doc README.rst

%changelog
%autochangelog
