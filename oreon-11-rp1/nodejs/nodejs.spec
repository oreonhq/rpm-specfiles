# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 60c6cdf11c3e9d5932fccd0eafae77f1152661584e129047684cb8646f228d3e

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           nodejs
Version:        26.13.1
Release:        1%{?dist}
Summary:        JavaScript runtime based on V8
License:        MIT
URL:            https://nodejs.org
Source0:        https://nodejs.org/dist/v%{version}/node-v%{version}.tar.gz
Patch0:         nodejs-shared-uv.patch
Patch1:         nodejs-llvm23-transitive.patch

BuildRequires:  oreon-rpm-macros
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  pkgconf
BuildRequires:  python3
BuildRequires:  python3-jinja2
BuildRequires:  brotli-devel
BuildRequires:  c-ares-devel
BuildRequires:  libicu-devel
BuildRequires:  libuv-devel
BuildRequires:  kernel-headers
BuildRequires:  libnghttp2-devel
BuildRequires:  openssl-devel
BuildRequires:  zlib-devel
BuildRequires:  procps
BuildRequires:  make

%description
Node.js is a JavaScript runtime built on Chrome's V8 JavaScript engine.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description devel
Headers and libraries for building addons against Node.js.

%prep
%oreon_sha256
%autosetup -n node-v%{version} -p1
mv deps/openssl/nodejs-openssl.cnf .
rm -rf deps/brotli deps/cares deps/openssl deps/zlib deps/v8/third_party/jinja2 tools/inspector_protocol/jinja2
mkdir -p deps/openssl
mv nodejs-openssl.cnf deps/openssl

%build
./configure \
  --ninja \
  --openssl-use-def-ca-store \
  --prefix=%{_prefix} \
  --libdir=%{_lib} \
  --shared-brotli \
  --shared-cares \
  --shared-libuv \
  --shared-nghttp2 \
  --shared-openssl \
  --shared-zlib \
  --with-intl=system-icu
%make_build

%install
%make_install
install -D -m644 LICENSE %{buildroot}%{_datadir}/licenses/%{name}/LICENSE

%check
./out/Release/node -e "console.log('test')"
./out/Release/node -e "require('assert').equal(process.versions.node, '%{version}')"

%ldconfig_scriptlets

%files
%license LICENSE
%doc README.md
%{_bindir}/node
%{_bindir}/npm
%{_bindir}/npx
%{_bindir}/corepack
%{_libdir}/libnode.so.*
%{_prefix}/lib/node_modules/
%{_mandir}/man1/node*

%files devel
%{_includedir}/node/
%{_libdir}/libnode.so
%{_libdir}/pkgconfig/*

%changelog
%autochangelog
