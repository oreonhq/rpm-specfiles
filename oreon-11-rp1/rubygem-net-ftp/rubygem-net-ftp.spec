# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 307817ccf7f428f79d083f7e36dbb46a9d1d375e0d23027824de1866f0b13b65
%global source1_hash 41c75c626be162060554e0aff8cb302dd36f69a241c83fa03c177157b719b96c
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

%global gem_name net-ftp

Name:           rubygem-%{gem_name}
Version:        0.3.9
Release:        4%{?dist}
Summary:        Support for the File Transfer Protocol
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
BuildRequires:  rubygem(time)
BuildRequires:  rubygem(ostruct)
Requires:       ruby(release)
Requires:       ruby(rubygems)
Requires:       rubygem(net-protocol)
Requires:       rubygem(time)
Provides:       rubygem(%{gem_name}) = %{version}
BuildArch:      noarch

%description
Support for the File Transfer Protocol.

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
sed -e '/def test_use_pasv_invalid_ip$/,/^  end/ s:^:#:' -i test/net/ftp/test_ftp.rb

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
%license BSDL
%license COPYING
%license LICENSE.txt

%oreon_files doc

%changelog
%autochangelog
