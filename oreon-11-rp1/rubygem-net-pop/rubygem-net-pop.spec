# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 848b4e982013c15b2f0382792268763b748cce91c9e91e36b0f27ed26420dff3
%global source1_hash f7aae9a69edac9989a5ded2d9d4546ee4c0b74c4ae0e682c54108d6412037680
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

%global gem_name net-pop

Name:           rubygem-%{gem_name}
Version:        0.1.2
Release:        4%{?dist}
Summary:        Ruby client library for POP3
License:        Ruby OR BSD-2-Clause
URL:            https://github.com/ruby/%{gem_name}
Source0:        https://rubygems.org/gems/%{gem_name}-%{version}.gem
Source1:        https://github.com/ruby/%{gem_name}/archive/v%{version}.tar.gz#/%{gem_name}-%{version}-tests.tar.gz
BuildRequires:  oreon-rpm-macros
BuildRequires:  ruby(release)
BuildRequires:  rubygems-devel
BuildRequires:  ruby
BuildRequires:  rubygem(rdoc)
BuildRequires:  rubygem(test-unit)
BuildRequires:  rubygem(net-protocol)
Requires:       ruby(release)
Requires:       ruby(rubygems)
Requires:       rubygem(net-protocol)
Provides:       rubygem(%{gem_name}) = %{version}
BuildArch:      noarch

%description
Ruby client library for POP3.

%package doc
Summary:        Documentation for %{name}
Requires:       %{name} = %{version}-%{release}
BuildArch:      noarch

%description doc
Documentation for %{name}.

%prep
%oreon_sha256
echo '%{source1_hash}  %{SOURCE1}' | sha256sum -c -
%setup -q -n %{gem_name}-%{version}
tar -xf %{SOURCE1} --strip-components=1 %{gem_name}-%{version}/test

%build
gem build ../%{gem_name}-%{version}.gemspec
%gem_install

%install
mkdir -p %{buildroot}%{gem_dir}
cp -a .%{gem_dir}/* %{buildroot}%{gem_dir}/

rm -rf %{buildroot}%{gem_cache} \
       %{buildroot}%{gem_instdir}/.github \
       %{buildroot}%{gem_instdir}/.gitignore \
       %{buildroot}%{gem_instdir}/Gemfile \
       %{buildroot}%{gem_instdir}/Rakefile \
       %{buildroot}%{gem_instdir}/%{gem_name}.gemspec

%oreon_autosplit \
  nodevel \
  doc:%{gem_docdir} \
  doc:%{gem_instdir}/README.md

%check
ruby -I lib -I test/lib -r helper -e 'Dir.glob("./test/**/test_*.rb", &method(:require))'

%oreon_files
%license LICENSE.txt

%oreon_files doc

%changelog
%autochangelog
