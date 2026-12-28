%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           oreon-app-labels
Version:        1
Release:        2%{?dist}
Summary:        Distinguish applications installed from different sources
License:        GPL-2.0-or-later
URL:            https://oreonhq.com/
Source0:        oreon-app-labels
Source1:        oreon-app-labels.path
Source2:        oreon-app-labels.service
Source3:        80-oreon-app-labels.preset
BuildArch:      noarch

BuildRequires:  oreon-rpm-macros
BuildRequires:  systemd-rpm-macros

Requires:       python3
Requires:       rpm
Requires:       systemd
Requires:       util-linux

%description
Adds source labels to application launchers when the same application
is installed from more than one source.

%prep
%setup -q -c -T

%install
install -D -m 0755 %{SOURCE0} %{buildroot}%{_libexecdir}/oreon-app-labels
install -D -m 0644 %{SOURCE1} %{buildroot}%{_userunitdir}/oreon-app-labels.path
install -D -m 0644 %{SOURCE2} %{buildroot}%{_userunitdir}/oreon-app-labels.service
install -D -m 0644 %{SOURCE3} %{buildroot}%{_userpresetdir}/80-oreon-app-labels.preset
%oreon_autosplit

%post
%systemd_user_post oreon-app-labels.path oreon-app-labels.service

%posttrans
if [ -d /run/systemd/system ]; then
for runtime in /run/user/[0-9]*; do
    [ -S "$runtime/bus" ] || continue
    uid=${runtime##*/}
    entry=$(getent passwd "$uid") || continue
    user=$(printf '%s\n' "$entry" | cut -d: -f1)
    home=$(printf '%s\n' "$entry" | cut -d: -f6)
    [ -n "$user" ] && [ -n "$home" ] || continue

    timeout 30 runuser -u "$user" -- env HOME="$home" XDG_RUNTIME_DIR="$runtime" DBUS_SESSION_BUS_ADDRESS="unix:path=$runtime/bus" systemctl --user daemon-reload || continue
    if timeout 30 runuser -u "$user" -- env HOME="$home" XDG_RUNTIME_DIR="$runtime" DBUS_SESSION_BUS_ADDRESS="unix:path=$runtime/bus" systemctl --user is-enabled --quiet oreon-app-labels.path; then
        timeout 30 runuser -u "$user" -- env HOME="$home" XDG_RUNTIME_DIR="$runtime" DBUS_SESSION_BUS_ADDRESS="unix:path=$runtime/bus" systemctl --user restart oreon-app-labels.path || :
        timeout 30 runuser -u "$user" -- env HOME="$home" XDG_RUNTIME_DIR="$runtime" DBUS_SESSION_BUS_ADDRESS="unix:path=$runtime/bus" systemctl --user start oreon-app-labels.service || :
    fi
done
fi
exit 0

%preun
if [ $1 -eq 0 ] && [ -d /run/systemd/system ]; then
for runtime in /run/user/[0-9]*; do
    [ -S "$runtime/bus" ] || continue
    uid=${runtime##*/}
    entry=$(getent passwd "$uid") || continue
    user=$(printf '%s\n' "$entry" | cut -d: -f1)
    home=$(printf '%s\n' "$entry" | cut -d: -f6)
    [ -n "$user" ] && [ -n "$home" ] || continue

    timeout 30 runuser -u "$user" -- env HOME="$home" XDG_RUNTIME_DIR="$runtime" DBUS_SESSION_BUS_ADDRESS="unix:path=$runtime/bus" systemctl --user stop oreon-app-labels.path oreon-app-labels.service || :
    timeout 30 runuser -u "$user" -- env HOME="$home" XDG_RUNTIME_DIR="$runtime" DBUS_SESSION_BUS_ADDRESS="unix:path=$runtime/bus" /usr/libexec/oreon-app-labels --clean || :
done
fi
%systemd_user_preun oreon-app-labels.path oreon-app-labels.service

%postun
%systemd_user_postun oreon-app-labels.path oreon-app-labels.service

%oreon_files

%changelog
%autochangelog
