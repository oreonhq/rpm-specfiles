%global source0_hash 3c6f1a20e86744077e83c9bacf879a5b13f659f1c07e9c5c57d6efc3cbe66c07
%global fontdir %{_fontbasedir}/hack

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           fonts-hack-ttf
Version:        3.003
Release:        1%{?dist}
Summary:        Typeface designed for source code
License:        MIT AND Bitstream-Vera
URL:            https://sourcefoundry.org/hack
Source0:        https://github.com/source-foundry/Hack/archive/refs/tags/v%{version}.tar.gz
BuildArch:      noarch

BuildRequires:  oreon-rpm-macros
BuildRequires:  fonts-srpm-macros
Requires:       fontconfig

%description
Hack is a typeface designed for source code.

%prep
%oreon_sha256
%autosetup -n Hack-%{version}

%install
install -d %{buildroot}%{fontdir}
install -p -m 0644 build/ttf/*.ttf %{buildroot}%{fontdir}
install -d %{buildroot}%{_fontconfig_templatedir}
install -d %{buildroot}%{_fontconfig_confdir}
install -p -m 0644 config/fontconfig/45-Hack.conf %{buildroot}%{_fontconfig_templatedir}/45-Hack.conf
ln -s %{_fontconfig_templatedir}/45-Hack.conf %{buildroot}%{_fontconfig_confdir}/45-Hack.conf
%oreon_filelist

%oreon_files
%license LICENSE.md

%changelog
%autochangelog
