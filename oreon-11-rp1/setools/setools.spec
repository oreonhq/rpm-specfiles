%global source0_hash 13a39cdccae7fc8454c41e5bf619514d84d7113ffcdcd0cf6ea7ef867a74937e
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

%global sepol_ver 3.11
%global selinux_ver 3.11

Name:           setools
Version:        4.7.1
Release:        1%{?dist}
Summary:        Policy analysis tools for SELinux
License:        GPL-2.0-only AND LGPL-2.1-only
URL:            https://github.com/SELinuxProject/setools
Source0:        %{url}/archive/refs/tags/%{version}.tar.gz#/setools-%{version}.tar.gz

BuildRequires:  oreon-rpm-macros
BuildRequires:  clang
BuildRequires:  flex
BuildRequires:  bison
BuildRequires:  swig
BuildRequires:  python3-devel
BuildRequires:  python3-cython
BuildRequires:  pyproject-rpm-macros
BuildRequires:  libsepol-devel >= %{sepol_ver}
BuildRequires:  libsepol-static >= %{sepol_ver}
BuildRequires:  libselinux-devel >= %{selinux_ver}

Requires:       python3-setools = %{version}-%{release}

%description
SETools is a collection of graphical tools, command-line tools, and
Python modules designed to facilitate SELinux policy analysis.

%package     console
Summary:     Policy analysis command-line tools for SELinux
License:     GPL-2.0-only
Requires:    python3-setools = %{version}-%{release}
Requires:    libselinux >= %{selinux_ver}

%description console
SETools is a collection of graphical tools, command-line tools, and
libraries designed to facilitate SELinux policy analysis.

This package includes the following console tools:

  sechecker    Check a policy against a configuration.
  sediff       Compare two policies to find differences.
  seinfo       List policy components.
  sesearch     Search rules (allow, type_transition, etc.)

%package     console-analyses
Summary:     Policy analysis command-line tools for SELinux
License:     GPL-2.0-only
Requires:    python3-setools = %{version}-%{release}
Requires:    libselinux >= %{selinux_ver}
Requires:    python3-networkx

%description console-analyses
SETools is a collection of graphical tools, command-line tools, and
libraries designed to facilitate SELinux policy analysis.

This package includes the following console tools:

  sedta        Perform domain transition analyses.
  seinfoflow   Perform information flow analyses.

%package     -n python3-setools
Summary:     Policy analysis tools for SELinux
License:     LGPL-2.1-only
Obsoletes:   setools-libs < 4.0.0

%description -n python3-setools
SETools is a collection of graphical tools, command-line tools, and
Python 3 modules designed to facilitate SELinux policy analysis.

%package     gui
Summary:     Policy analysis graphical tools for SELinux
License:     GPL-2.0-only
Requires:    python3-setools = %{version}-%{release}
Requires:    python3-pyqt6
Requires:    python3-networkx

%description gui
SETools is a collection of graphical tools, command-line tools, and
Python modules designed to facilitate SELinux policy analysis.

%package     mcp
Summary:     Policy analysis MCP server for SELinux
License:     GPL-2.0-only
Requires:    python3-setools = %{version}-%{release}

%description mcp
The setools-mcp package exposes SELinux policy analysis through an MCP server.

%prep
%oreon_sha256
%autosetup -n setools-%{version} -p1

%generate_buildrequires
%pyproject_buildrequires

%build
%pyproject_wheel

%install
%pyproject_install
%oreon_autosplit \
  console:%{_bindir}/sechecker \
  console:%{_bindir}/sediff \
  console:%{_bindir}/seinfo \
  console:%{_bindir}/sesearch \
  console:%{_mandir}/man1/sechecker.1* \
  console:%{_mandir}/man1/sediff.1* \
  console:%{_mandir}/man1/seinfo.1* \
  console:%{_mandir}/man1/sesearch.1* \
  console:%{_mandir}/*/man1/sediff.1* \
  console:%{_mandir}/*/man1/seinfo.1* \
  console:%{_mandir}/*/man1/sesearch.1* \
  console-analyses:%{_bindir}/sedta \
  console-analyses:%{_bindir}/seinfoflow \
  console-analyses:%{_mandir}/man1/sedta.1* \
  console-analyses:%{_mandir}/man1/seinfoflow.1* \
  console-analyses:%{_mandir}/*/man1/sedta.1* \
  console-analyses:%{_mandir}/*/man1/seinfoflow.1* \
  python3-setools:%{python3_sitearch}/setools \
  python3-setools:%{python3_sitearch}/setools-* \
  gui:%{_bindir}/apol \
  gui:%{python3_sitearch}/setoolsgui \
  gui:%{_mandir}/man1/apol.1* \
  gui:%{_mandir}/*/man1/apol.1* \
  mcp:%{_bindir}/setools-mcp

%files

%oreon_files console
%license COPYING.GPL

%oreon_files console-analyses
%license COPYING.GPL

%oreon_files -n python3-setools
%license COPYING COPYING.LGPL

%oreon_files gui
%license COPYING.GPL

%oreon_files mcp
%license COPYING.GPL

%changelog
%autochangelog
