%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           oreon-app-labels
Version:        1
Release:        1%{?dist}
Summary:        Distinguish applications installed from different sources
License:        GPL-2.0-or-later
URL:            https://oreonhq.com/
Source0:        oreon-app-labels
Source1:        90-oreon-app-labels
Source2:        oreon-app-labels.sh
Source3:        oreon-app-labels.path
Source4:        oreon-app-labels.service
Source5:        80-oreon-app-labels.preset
BuildArch:      noarch

BuildRequires:  oreon-rpm-macros
BuildRequires:  systemd-rpm-macros

Requires:       python3
Requires:       rpm
Requires:       systemd

%description
Adds source labels to application launchers when the same application
is installed from more than one source.

%prep
%setup -q -c -T

%install
install -D -m 0755 %{SOURCE0} %{buildroot}%{_libexecdir}/oreon-app-labels
install -D -m 0755 %{SOURCE1} %{buildroot}%{_systemd_user_env_generator_dir}/90-oreon-app-labels
install -D -m 0644 %{SOURCE2} %{buildroot}%{_sysconfdir}/profile.d/oreon-app-labels.sh
install -D -m 0644 %{SOURCE3} %{buildroot}%{_userunitdir}/oreon-app-labels.path
install -D -m 0644 %{SOURCE4} %{buildroot}%{_userunitdir}/oreon-app-labels.service
install -D -m 0644 %{SOURCE5} %{buildroot}%{_userpresetdir}/80-oreon-app-labels.preset
%oreon_autosplit

%post
%systemd_user_post oreon-app-labels.path oreon-app-labels.service

%preun
%systemd_user_preun oreon-app-labels.path oreon-app-labels.service

%postun
%systemd_user_postun oreon-app-labels.path oreon-app-labels.service

%oreon_files

%changelog
%autochangelog
