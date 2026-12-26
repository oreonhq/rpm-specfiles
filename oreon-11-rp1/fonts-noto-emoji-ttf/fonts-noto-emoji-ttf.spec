%global source0_hash 04f3d1e5605edebebac00a7a0becb390a4a3ead015066905b27935b30c18e745
%global fontdir %{_fontbasedir}/noto

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           fonts-noto-emoji-ttf
Version:        2.051
Release:        2%{?dist}
Summary:        Google Noto emoji fonts
License:        OFL-1.1
URL:            https://github.com/googlefonts/noto-emoji
Source0:        https://github.com/googlefonts/noto-emoji/archive/v%{version}/font-noto-emoji-%{version}.tar.gz
Source1:        66-noto-color-emoji.conf
BuildArch:      noarch

BuildRequires:  oreon-rpm-macros
BuildRequires:  fonts-srpm-macros
Requires:       fontconfig
Provides:       google-noto-emoji-fonts = %{version}-%{release}

%description
Google Noto Color Emoji font.

%prep
%oreon_sha256
%autosetup -n noto-emoji-%{version}

%install
install -d %{buildroot}%{fontdir}
install -p -m 0644 fonts/NotoColorEmoji.ttf %{buildroot}%{fontdir}/NotoColorEmoji.ttf
install -d %{buildroot}%{_fontconfig_templatedir}
install -d %{buildroot}%{_fontconfig_confdir}
install -p -m 0644 %{SOURCE1} %{buildroot}%{_fontconfig_templatedir}/66-noto-color-emoji.conf
ln -s %{_fontconfig_templatedir}/66-noto-color-emoji.conf %{buildroot}%{_fontconfig_confdir}/66-noto-color-emoji.conf
%oreon_filelist

%oreon_files
%license LICENSE

%changelog
%autochangelog
