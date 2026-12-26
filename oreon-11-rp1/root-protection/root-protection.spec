# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global commit ed331c0b920fe1cd2600275b6c90c7939626e8ca
%global source0_hash 6b39e15fe2c212dd01c99fe0c817ba60334d7fb55948e1bb46702c03c51b2f3c
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           root-protection
Version:        2.2.0
Release:        2%{?dist}
Summary:        Universal backup, restore, and root protection for Oreon Linux
License:        GPL-3.0-only
URL:            https://oreonhq.com
Source0:        https://tarballs.oreonhq.com/%{name}-%{version}.tar.gz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake >= 3.16
BuildRequires:  ninja-build
BuildRequires:  gcc-c++
BuildRequires:  qt6-qtbase-devel
BuildRequires:  systemd-rpm-macros
BuildRequires:  python3-devel

Requires:       rsync
Requires:       grub2-tools
Requires:       tar
Requires:       zstd
Requires:       polkit
Requires:       util-linux
Requires:       dracut
Requires:       sudo
Requires:       (libdnf5-plugin-actions if dnf5)
Requires:       qt6-qtbase-gui%{?_isa}
%{?systemd_requires}
Recommends:     breeze

Provides:       oreon-root-protection = %{version}-%{release}

%description
Oreon Root Protection takes space-efficient hardlink snapshots of / on any
filesystem that supports hardlinks (ext4, xfs, btrfs), optional native btrfs
subvolume snapshots, external tar+zstd backups, GRUB overlay rollback,
permanent merge restore, soft interactive root guard, and dnf transaction
snapshots. Protect root without making it immutable.

%prep
%oreon_sha256
%autosetup -n %{name}-%{version}

%build
%cmake -DORP_BUILD_GUI=ON -DORP_BUILD_TESTS=OFF
%cmake_build

%install
%cmake_install
install -d %{buildroot}%{_localstatedir}/lib/root-protection/snaps
install -d %{buildroot}%{_localstatedir}/lib/root-protection/backups
install -d %{buildroot}%{_localstatedir}/log/root-protection
install -d %{buildroot}/boot/root-protection/bls
install -D -m 0644 guard/patterns.toml %{buildroot}%{_sysconfdir}/root-protection/patterns.toml
%oreon_autosplit skip:%{_sysconfdir}/root-protection skip:%{_sysconfdir}/dnf/plugins/root_protection.conf skip:%{_sysconfdir}/profile.d/root-protection-guard.sh skip:%{_sysconfdir}/sudoers.d/root-protection skip:%{_sysconfdir}/dnf/libdnf5-plugins/actions.d/root-protection.actions

%pre
getent group root-protection >/dev/null || groupadd -r root-protection 2>/dev/null || true

%post
mkdir -p /var/lib/root-protection/snaps /var/lib/root-protection/backups /var/log/root-protection /boot/root-protection/bls
chmod 700 /var/lib/root-protection/snaps /var/lib/root-protection/backups 2>/dev/null || true
%systemd_post root-protection-snapshot.timer root-protection-weekly.timer root-protection-health.timer orpd.service root-protection-initramfs.service
systemctl enable --now root-protection-snapshot.timer root-protection-weekly.timer root-protection-health.timer >/dev/null 2>&1 || true
systemctl enable --now orpd.service >/dev/null 2>&1 || true
systemctl enable root-protection-initramfs.service >/dev/null 2>&1 || true
systemctl start --no-block root-protection-initramfs.service >/dev/null 2>&1 || true
if [ -x /usr/bin/root-protection ]; then
  /usr/bin/root-protection set general.enabled=true >/dev/null 2>&1 || true
  if [ -d /run/systemd/system ] && [ -x /usr/bin/systemd-run ]; then
    /usr/bin/systemd-run --no-block --collect --quiet --property=Nice=10 --property=IOSchedulingClass=best-effort --property=IOSchedulingPriority=7 /usr/bin/root-protection enable >/dev/null 2>&1 || true
  else
    /usr/bin/root-protection enable >/dev/null 2>&1 || true
  fi
fi
if [ -x /usr/libexec/root-protection/fix-grub-layout ]; then
  /usr/libexec/root-protection/fix-grub-layout >/dev/null 2>&1 || true
fi

%preun
%systemd_preun root-protection-snapshot.timer root-protection-weekly.timer root-protection-health.timer orpd.service root-protection-initramfs.service
if [ $1 -eq 0 ] && [ -x /usr/bin/root-protection ]; then
  /usr/bin/root-protection disable >/dev/null 2>&1 || true
fi

%postun
%systemd_postun_with_restart orpd.service
if [ $1 -eq 0 ]; then
  systemctl disable --now root-protection-snapshot.timer root-protection-weekly.timer root-protection-health.timer orpd.service >/dev/null 2>&1 || true
  rm -f /run/root-protection/guard-off-until /var/lib/root-protection/.initramfs-regen 2>/dev/null || true
fi

%oreon_files
%license LICENSE
%doc README.md
%config(noreplace) %{_sysconfdir}/root-protection/config.toml
%config(noreplace) %{_sysconfdir}/root-protection/patterns.toml
%config(noreplace) %{_sysconfdir}/dnf/plugins/root_protection.conf
%config(noreplace) %{_sysconfdir}/profile.d/root-protection-guard.sh
%attr(0440,root,root) %config(noreplace) %{_sysconfdir}/sudoers.d/root-protection
%config(noreplace) %{_sysconfdir}/dnf/libdnf5-plugins/actions.d/root-protection.actions
%dir %{_localstatedir}/lib/root-protection
%dir %{_localstatedir}/lib/root-protection/snaps
%dir %{_localstatedir}/lib/root-protection/backups
%dir %{_localstatedir}/log/root-protection
%dir /boot/root-protection
%dir /boot/root-protection/bls

%changelog
%autochangelog
