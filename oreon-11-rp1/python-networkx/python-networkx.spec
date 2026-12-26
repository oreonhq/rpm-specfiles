%global source0_hash 41b53397dd99965dce78feefe320b493b135ab883e18a8f93b14e8c1387e8a50
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

%global giturl https://github.com/networkx/networkx

Name:           python-networkx
Version:        3.7
Release:        1%{?dist}
Summary:        Creates and Manipulates Graphs and Networks
License:        BSD-3-Clause
URL:            https://networkx.org/
Source0:        %{giturl}/archive/networkx-%{version}.tar.gz#/python-networkx-%{version}.tar.gz
BuildArch:      noarch

BuildRequires:  oreon-rpm-macros
BuildRequires:  python3-devel
BuildRequires:  pyproject-rpm-macros

%description
NetworkX is a Python package for the creation, manipulation, and study of the
structure, dynamics, and functions of complex networks.

%package -n python3-networkx
Summary:        Creates and Manipulates Graphs and Networks

%description -n python3-networkx
NetworkX is a Python 3 package for the creation, manipulation, and study of
the structure, dynamics, and functions of complex networks.

%prep
%oreon_sha256
%autosetup -n networkx-networkx-%{version}

%generate_buildrequires
%pyproject_buildrequires

%build
%pyproject_wheel

%install
%pyproject_install
%oreon_autosplit \
  python3-networkx:%{python3_sitelib}

%oreon_files -n python3-networkx
%license LICENSE.txt
%doc README.rst

%changelog
%autochangelog
