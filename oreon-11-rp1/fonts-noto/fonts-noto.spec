%global source0_hash 2862862d5c4b52aeb5c6f2244b96eb3e3063a5aec8bd58ae03122a7e40f1ade3
%global fontdir %{_fontbasedir}/noto

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           fonts-noto
Version:        2026.10.01
Release:        2%{?dist}
Summary:        Google Noto fonts
License:        OFL-1.1
URL:            https://github.com/notofonts/notofonts.github.io
Source0:        https://github.com/notofonts/notofonts.github.io/archive/refs/tags/noto-monthly-release-%{version}.zip
Source1:        66-noto-sans.conf
Source2:        66-noto-serif.conf
Source3:        66-noto-mono.conf
BuildArch:      noarch

BuildRequires:  oreon-rpm-macros
BuildRequires:  fonts-srpm-macros
BuildRequires:  unzip
Requires:       fontconfig
Provides:       google-noto-sans-fonts = %{version}-%{release}
Provides:       google-noto-serif-fonts = %{version}-%{release}

%description
Google Noto TrueType font families.

%package extra
Summary:        Google Noto fonts additional variants
Requires:       %{name} = %{version}-%{release}

%description extra
Additional weights and widths for Google Noto font families.

%prep
%oreon_sha256
%autosetup -n notofonts.github.io-noto-monthly-release-%{version}

%install
install -d %{buildroot}%{fontdir}
install -p -m 0644 fonts/Noto*/hinted/ttf/*.ttf %{buildroot}%{fontdir}
install -d %{buildroot}%{_fontconfig_templatedir}
install -d %{buildroot}%{_fontconfig_confdir}
for conf in %{SOURCE1} %{SOURCE2} %{SOURCE3}; do
  name=$(basename "$conf")
  install -p -m 0644 "$conf" "%{buildroot}%{_fontconfig_templatedir}/$name"
  ln -s "%{_fontconfig_templatedir}/$name" "%{buildroot}%{_fontconfig_confdir}/$name"
done
%oreon_filelist
mv %{_builddir}/%{name}.files %{_builddir}/%{name}.files.all
grep -E '(^%dir |/66-noto-|/Noto[^/]*-(Regular|Bold|Italic|BoldItalic)\.ttf$)' %{_builddir}/%{name}.files.all > %{_builddir}/%{name}.files
grep -vE '(^%dir |/66-noto-|/Noto[^/]*-(Regular|Bold|Italic|BoldItalic)\.ttf$)' %{_builddir}/%{name}.files.all > %{_builddir}/%{name}-extra.files

%oreon_files
%license fonts/LICENSE

%oreon_files extra
%license fonts/LICENSE

%changelog
%autochangelog
