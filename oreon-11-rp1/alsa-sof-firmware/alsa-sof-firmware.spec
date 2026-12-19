# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 533f63e3a6d94c09ce05a782657b675fa683ff20787c0979226cf563ec79f517

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

%global debug_package %{nil}

Name:           alsa-sof-firmware
Version:        2025.12.2
Release:        1%{?dist}
Summary:        Sound Open Firmware binaries and topologies
License:        BSD-3-Clause AND Apache-2.0
URL:            https://thesofproject.github.io
BuildArch:      noarch
Source0:        https://github.com/thesofproject/sof-bin/releases/download/v%{version}/sof-bin-%{version}.tar.gz

BuildRequires:  oreon-rpm-macros

%description
Firmware and topology files for Sound Open Firmware (SOF) audio DSPs.

%prep
%oreon_sha256
%autosetup -n sof-bin-%{version}

%install
mkdir -p %{buildroot}%{_prefix}/lib/firmware/intel
for folder in sof sof-ipc4 sof-ipc4-lib sof-ipc4-tplg sof-tplg; do
  cp -a "$folder" "%{buildroot}%{_prefix}/lib/firmware/intel/$folder-v%{version}"
  ln -s "$folder-v%{version}" "%{buildroot}%{_prefix}/lib/firmware/intel/$folder"
done
ln -s sof-ipc4-tplg %{buildroot}%{_prefix}/lib/firmware/intel/sof-ace-tplg
%oreon_filelist

%oreon_files
%license LICENCE.Intel LICENCE.NXP

%changelog
%autochangelog
