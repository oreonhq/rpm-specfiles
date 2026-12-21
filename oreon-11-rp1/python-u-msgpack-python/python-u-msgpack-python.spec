# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 3f632940c2db108d71210795463e249b47e89a08eec0d54a5cdc1a202505ede9
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           python-u-msgpack-python
Version:        2.9.0
Release:        1%{?dist}
Summary:        MessagePack serializer written in Python
License:        MIT
URL:            https://github.com/vsergeev/u-msgpack-python
Source0:        https://files.pythonhosted.org/packages/cc/c2/8a6d3a0427d5d46aca3b617fa2ca1672d4b490555bd4bfd1375b5f84fe0d/u_msgpack_python-%{version}.tar.gz
BuildArch:      noarch

%description
A MessagePack serializer and deserializer written in Python.

%package -n python3-u-msgpack-python
Summary:        %{summary}
BuildRequires:  oreon-rpm-macros
BuildRequires:  python3-devel

%description -n python3-u-msgpack-python
A MessagePack serializer and deserializer written in Python.

%prep
%oreon_sha256
%autosetup -n u_msgpack_python-%{version}

%generate_buildrequires
%pyproject_buildrequires

%build
%pyproject_wheel

%install
%pyproject_install
%pyproject_save_files umsgpack

%check
%pyproject_check_import -t

%files -n python3-u-msgpack-python -f %{pyproject_files}
%license LICENSE
%doc README.md

%changelog
%autochangelog
