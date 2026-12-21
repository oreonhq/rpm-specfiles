# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 0ae5c188a2f5db22df72fe5e74dcbc122afb52031a86dbac33e78a86db39c65e
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: typescript
Version: 6.0.2
Release: 1%{?dist}
Summary: A language for application-scale JavaScript
License: Apache-2.0
URL: https://www.typescriptlang.org
Source0: https://registry.npmjs.org/typescript/-/typescript-%{version}.tgz
BuildArch: noarch

Requires: nodejs
Provides: npm(typescript) = %{version}

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: nodejs
%endif

%description
TypeScript is a language for application-scale JavaScript. TypeScript adds
optional types to JavaScript that support tools for large-scale JavaScript
applications for any browser, for any host, on any OS. TypeScript compiles to
readable, standards-based JavaScript.

%prep
%oreon_sha256
%autosetup -n package -p1

%build

%install
mkdir -p %{buildroot}%{_prefix}/lib/node_modules/typescript
cp -pr package.json bin lib %{buildroot}%{_prefix}/lib/node_modules/typescript
mkdir -p %{buildroot}%{_bindir}
ln -s ../lib/node_modules/typescript/bin/tsc %{buildroot}%{_bindir}/tsc
ln -s ../lib/node_modules/typescript/bin/tsserver %{buildroot}%{_bindir}/tsserver
%files
%license LICENSE.txt
%{_prefix}/lib/node_modules/typescript
%{_bindir}/tsc
%{_bindir}/tsserver
