# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

Name:           oreon-rpm-macros
Version:        1
Release:        37%{?dist}
Summary:        Build macros for Oreon packages
License:        MIT
URL:            https://github.com/oreonhq/rpm-specfiles

Source0:        macros.oreon
Source1:        oreon-build
Source2:        oreon-gpgverify
Source3:        oreon-pyfiles
Source4:        oreon_python.attr
Source5:        oreon-pythondeps
Source6:        oreon-bootstrap
Source7:        oreon-cmakedeps
Source8:        cmake.attr

BuildArch:      noarch
Requires:       python3-dnf
Requires:       llvm
Provides:       gpgverify = %{version}-%{release}
Provides:       openpgpverify = %{version}-%{release}
Requires:       %{name}-python = %{version}-%{release}

%description
Macros and helpers that Oreon specs use to configure, build, and install
software.

%package python
Summary:        Python helpers for Oreon packages
Requires:       %{name} = %{version}-%{release}
Requires:       python3

%description python
File lists and dependency generation for Python packages.

%prep

%build
:

%install
install -D -p -m 644 %{SOURCE0} %{buildroot}%{_rpmconfigdir}/macros.d/macros.oreon
install -D -p -m 755 %{SOURCE1} %{buildroot}%{_libexecdir}/oreon-rpm-macros/oreon-build
install -D -p -m 755 %{SOURCE2} %{buildroot}%{_libexecdir}/oreon-rpm-macros/oreon-gpgverify
ln -s oreon-rpm-macros/oreon-gpgverify %{buildroot}%{_libexecdir}/gpgverify
install -D -p -m 755 %{SOURCE6} %{buildroot}%{_libexecdir}/oreon-rpm-macros/oreon-bootstrap
install -D -p -m 755 %{SOURCE3} %{buildroot}%{_libexecdir}/oreon-rpm-macros/oreon-pyfiles
install -D -p -m 644 %{SOURCE4} %{buildroot}%{_rpmconfigdir}/fileattrs/oreon_python.attr
install -D -p -m 755 %{SOURCE5} %{buildroot}%{_rpmconfigdir}/oreon/oreon-pythondeps
install -D -p -m 644 %{SOURCE8} %{buildroot}%{_rpmconfigdir}/fileattrs/cmake.attr
install -D -p -m 755 %{SOURCE7} %{buildroot}%{_rpmconfigdir}/oreon/oreon-cmakedeps

%files
%dir %{_libexecdir}/oreon-rpm-macros
%{_libexecdir}/oreon-rpm-macros/oreon-build
%{_libexecdir}/oreon-rpm-macros/oreon-gpgverify
%{_libexecdir}/gpgverify
%{_libexecdir}/oreon-rpm-macros/oreon-bootstrap
%{_rpmconfigdir}/macros.d/macros.oreon
%dir %{_rpmconfigdir}/oreon
%{_rpmconfigdir}/fileattrs/oreon_python.attr
%{_rpmconfigdir}/oreon/oreon-pythondeps
%{_rpmconfigdir}/fileattrs/cmake.attr
%{_rpmconfigdir}/oreon/oreon-cmakedeps

%files python
%{_libexecdir}/oreon-rpm-macros/oreon-pyfiles

%changelog
%autochangelog
