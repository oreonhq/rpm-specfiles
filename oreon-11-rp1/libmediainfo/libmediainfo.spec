# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash c08b2d87b2fb5edb4526c2a8a317eb1f2cff44807e4631a037ca9f9a1d455054
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: libmediainfo
Version: 26.05
Release: 1%{?dist}
Summary: Library for reading information from media files
License: BSD-2-Clause
URL: https://github.com/MediaArea/MediaInfoLib
Source0: http://mediaarea.net/download/source/libmediainfo/%{version}/libmediainfo_%{version}.tar.xz

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: cmake
BuildRequires: ninja-build
BuildRequires: patchelf
BuildRequires: gcc-c++
BuildRequires: doxygen
BuildRequires: pkgconfig(libzen)
BuildRequires: pkgconfig(zlib)
BuildRequires: pkgconfig(libcurl)
BuildRequires: pkgconfig(tinyxml2)
%endif

%description
MediaInfoLib is a convenient unified display of the most relevant technical
and tag data for video and audio files.

%package devel
Summary: Development files for %{name}
Requires: %{name}%{?_isa} = %{version}-%{release}
Requires: libzen-devel%{?_isa} >= 0.4.41

%description devel
The %{name}-devel package contains libraries and header files for
developing applications that use %{name}.

%prep
%oreon_sha256
%autosetup -n MediaInfoLib -p1

%build
cp Release/ReadMe_DLL_Linux.txt ReadMe.txt
mv History_DLL.txt History.txt
(cd Source/Doc && doxygen -u Doxyfile && doxygen Doxyfile)
cp Source/Doc/*.html .
rm -rf Source/ThirdParty/tinyxml2
cd Project/CMake
%oreon_cmake
%oreon_cmake_build

%install
cd Project/CMake
%oreon_cmake_install
cd -
install -m 644 -p Source/MediaInfoDLL/MediaInfoDLL.cs Source/MediaInfoDLL/MediaInfoDLL.JNA.java Source/MediaInfoDLL/MediaInfoDLL.JNative.java Source/MediaInfoDLL/MediaInfoDLL.py Source/MediaInfoDLL/MediaInfoDLL3.py %{buildroot}%{_includedir}/MediaInfoDLL/
rm -f %{buildroot}%{_libdir}/*.la
find %{buildroot} -type f | while read -r f; do
  file -b "$f" | grep -q '^ELF' || continue
  r=$(patchelf --print-rpath "$f")
  if [ -n "$r" ]; then
    chmod u+w "$f"
    patchelf --remove-rpath "$f"
  fi
done
%oreon_filelist_devel

%files -f %{_builddir}/%{name}.files
%license License.html
%doc History.txt ReadMe.txt

%files devel -f %{_builddir}/%{name}-devel.files
%doc Changes.txt Documentation.html Doc Source/Example
