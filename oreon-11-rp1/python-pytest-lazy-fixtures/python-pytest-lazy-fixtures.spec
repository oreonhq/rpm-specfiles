%global source0_hash 8684abfd4914ea01f1e2f7b24524739344421d8f3f12286fb3100fb5681e1181
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           python-pytest-lazy-fixtures
Version:        1.4.1
Release:        1%{?dist}
Summary:        Allows you to use fixtures in @pytest.mark.parametrize
License:        MIT
URL:            https://github.com/dev-petrov/pytest-lazy-fixtures
Source0:        https://files.pythonhosted.org/packages/02/e9/19deae3ec38f0c09c59d5d4ba0b66786b49512a24a5307213956720efa69/pytest_lazy_fixtures-%{version}.tar.gz
BuildArch:      noarch

BuildRequires:  oreon-rpm-macros
BuildRequires:  python3-devel

%global _description %{expand:
Allows you to use fixtures in @pytest.mark.parametrize.}

%description %_description

%package -n     python3-pytest-lazy-fixtures
Summary:        %{summary}

%description -n python3-pytest-lazy-fixtures %_description

%prep
%oreon_sha256
%autosetup -p1 -n pytest_lazy_fixtures-%{version}

%generate_buildrequires
%pyproject_buildrequires

%build
%pyproject_wheel

%install
%pyproject_install
%pyproject_save_files pytest_lazy_fixtures

%check
%pyproject_check_import

%files -n python3-pytest-lazy-fixtures -f %{pyproject_files}

%changelog
%autochangelog
