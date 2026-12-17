# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 6101c1aa00ff933d1b65ee5d167f76e8d71b9ac5b378b0111277723ebda7c163
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

%bcond_with check

%global qt_module qtwebengine

%if 0%{?unstable}
%global prerelease rc
%endif

%global examples 1

Summary: Qt6 - WebEngine component
Name:    qt6-%{qt_module}
Version: 6.11.2
Release: %{autorelease}

License: LGPL-2.1-only AND LGPL-3.0-only AND GPL-3.0-only WITH Qt-GPL-exception-1.0
Url:     http://qt.io
%global  majmin %(echo %{version} | cut -d. -f1-2)
%global  qt_version %(echo %{version} | cut -d~ -f1)

%if 0%{?unstable}
Source0: https://download.qt.io/development_releases/qt/%{majmin}/%{qt_version}/submodules/%{qt_module}-everywhere-src-%{qt_version}-%{prerelease}.tar.xz
%else
Source0: https://download.qt.io/official_releases/qt/%{majmin}/%{version}/submodules/%{qt_module}-everywhere-src-%{version}.tar.xz
%endif
Patch0:  01-toolchain.patch
Patch1:  02-extra-gn.patch
Patch2:  03-gn-bootstrap.patch
Patch3:  05-missing-gn-deps.patch
Patch4:  qtwebengine-6.11.0-gcc17.patch
Patch5:  qtwebengine-6.11.2-CVE-2026-111943.patch

BuildRequires: oreon-rpm-macros
BuildRequires: cmake
BuildRequires: clang
BuildRequires: gcc-c++
BuildRequires: gcc
BuildRequires: ninja-build
BuildRequires: bison
BuildRequires: flex
BuildRequires: gperf
BuildRequires: perl
BuildRequires: pkgconf
BuildRequires: nodejs
BuildRequires: python3.15
BuildRequires: python3-html5lib
BuildRequires: qt6-rpm-macros
BuildRequires: qt6-qtbase-private-devel >= %{version}
BuildRequires: qt6-qtbase-devel
%{?_qt6:Requires: %{_qt6}%{?_isa} = %{_qt6_version}}
BuildRequires: qt6-qtdeclarative-devel
BuildRequires: qt6-qttools-devel
BuildRequires: qt6-qtwebchannel-devel
BuildRequires: qt6-qtwebsockets-devel
BuildRequires: qt6-qtpositioning-devel
BuildRequires: alsa-lib-devel
BuildRequires: brotli-devel
BuildRequires: bzip2-devel
BuildRequires: cairo-devel
BuildRequires: cups-devel
BuildRequires: dbus-devel
BuildRequires: expat-devel
BuildRequires: pkgconfig(libavcodec)
BuildRequires: pkgconfig(libavformat)
BuildRequires: pkgconfig(libavutil)
BuildRequires: fontconfig-devel
BuildRequires: freetype-devel
BuildRequires: harfbuzz-devel
BuildRequires: libicu-devel
BuildRequires: krb5-devel
BuildRequires: lcms2-devel
BuildRequires: libdrm-devel
BuildRequires: libepoxy-devel
BuildRequires: libevent-devel
BuildRequires: libjpeg-turbo-devel
BuildRequires: libpng-devel
BuildRequires: libtiff-devel
BuildRequires: libva-devel
BuildRequires: libwebp-devel
BuildRequires: libX11-devel
BuildRequires: libXcomposite-devel
BuildRequires: libXcursor-devel
BuildRequires: libXdamage-devel
BuildRequires: libXext-devel
BuildRequires: libXfixes-devel
BuildRequires: libXi-devel
BuildRequires: libXrandr-devel
BuildRequires: libXtst-devel
BuildRequires: libxcb-devel
BuildRequires: libxkbcommon-devel
BuildRequires: libxkbfile-devel
BuildRequires: libxml2-devel
BuildRequires: libxshmfence-devel
BuildRequires: libxslt-devel
BuildRequires: mesa-libgbm-devel
BuildRequires: mesa-libGL-devel
BuildRequires: mesa-libEGL-devel
BuildRequires: pkgconfig(minizip)
BuildRequires: nspr-devel
BuildRequires: nss-devel
BuildRequires: openh264-devel
BuildRequires: openjpeg-devel
BuildRequires: opus-devel
BuildRequires: pciutils-devel
BuildRequires: pipewire-devel
BuildRequires: pulseaudio-libs-devel
BuildRequires: snappy-devel
BuildRequires: systemd-devel
BuildRequires: vulkan-headers
BuildRequires: vulkan-loader-devel
BuildRequires: xorgproto
BuildRequires: zlib-devel
BuildRequires: pkgconfig(xkbcommon) >= 0.5.0

Requires: hwdata

%description
The Qt WebEngine module provides a web browser engine based on the Chromium
content API. It allows Qt applications to display and interact with web
content, and includes the Qt Pdf libraries.

%package devel
Summary: Development files for %{name}
Requires: %{name}%{?_isa} = %{version}-%{release}
Requires: qt6-qtbase-devel%{?_isa}
%description devel
%{summary}.

%if 0%{?examples}
%package examples
Summary: Programming examples for %{name}
Requires: %{name}%{?_isa} = %{version}-%{release}
%description examples
%{summary}.
%endif

%prep
%oreon_sha256
%autosetup -n %{qt_module}-everywhere-src-%{qt_version}%{?unstable:-%{prerelease}} -p1

%build
export NODEJS_EXECUTABLE=%{_bindir}/node
export EXTRA_GN="link_pulseaudio=true rtc_link_pipewire=true symbol_level=1 use_dwarf5=true"
%cmake_qt6 \
  -DQT_BUILD_EXAMPLES:BOOL=%{?examples:ON}%{!?examples:OFF} \
  -DQT_INSTALL_EXAMPLES_SOURCES=%{?examples:ON}%{!?examples:OFF} \
  -DINSTALL_GN=OFF \
  -DQT_FEATURE_qtpdf_build=ON \
  -DQT_FEATURE_qtpdf_quick_build=ON \
  -DQT_FEATURE_qtpdf_widgets_build=ON \
  -DQT_FEATURE_pdf_v8=ON \
  -DQT_FEATURE_qtwebengine_build=ON \
  -DQT_FEATURE_qtwebengine_quick_build=ON \
  -DQT_FEATURE_qtwebengine_widgets_build=ON \
  -DQT_FEATURE_webenginedriver=ON \
  -DQT_FEATURE_webengine_system_alsa=ON \
  -DQT_FEATURE_webengine_proprietary_codecs=ON \
  -DQT_FEATURE_webengine_system_openh264=ON \
  -DQT_FEATURE_webengine_geolocation=ON \
  -DQT_FEATURE_webengine_jumbo_build=ON \
  -DQT_FEATURE_webengine_kerberos=ON \
  -DQT_FEATURE_webengine_system_pulseaudio=ON \
  -DQT_FEATURE_webengine_webrtc_pipewire=ON \
  -DQT_FEATURE_webengine_system_icu=ON \
  -DQT_FEATURE_webengine_vaapi=ON \
  -DQT_FEATURE_webengine_vulkan=ON \
  -DQT_FEATURE_webengine_embedded_build=OFF \
  -DQT_FEATURE_webengine_extensions=ON \
  -DQT_FEATURE_webengine_ozone_x11=ON \
  -DQT_FEATURE_webengine_pepper_plugins=ON \
  -DQT_FEATURE_webengine_printing_and_pdf=ON \
  -DQT_FEATURE_webengine_spellchecker=ON \
  -DQT_FEATURE_webengine_webchannel=ON \
  -DQT_FEATURE_webengine_webrtc=ON \
  -DQT_FEATURE_webengine_system_ffmpeg=ON \
  -DQT_FEATURE_webengine_system_freetype=ON \
  -DQT_FEATURE_webengine_system_gbm=ON \
  -DQT_FEATURE_webengine_system_glib=ON \
  -DQT_FEATURE_webengine_system_harfbuzz=ON \
  -DQT_FEATURE_webengine_system_lcms2=ON \
  -DQT_FEATURE_webengine_system_libevent=ON \
  -DQT_FEATURE_webengine_system_libjpeg=ON \
  -DQT_FEATURE_webengine_system_libopenjpeg2=ON \
  -DQT_FEATURE_webengine_system_libpci=ON \
  -DQT_FEATURE_webengine_system_libpng=ON \
  -DQT_FEATURE_webengine_system_libtiff=ON \
  -DQT_FEATURE_webengine_system_libudev=ON \
  -DQT_FEATURE_webengine_system_libwebp=ON \
  -DQT_FEATURE_webengine_system_libxml=ON \
  -DQT_FEATURE_webengine_system_minizip=ON \
  -DQT_FEATURE_webengine_system_opus=ON \
  -DQT_FEATURE_webengine_system_snappy=ON \
  -DQT_FEATURE_webengine_system_zlib=ON

%cmake_build

%install
%cmake_install

if [ -L %{buildroot}%{_bindir}/QtWebEngineProcess6 ] && [ ! -e %{buildroot}%{_bindir}/QtWebEngineProcess6 ]; then
  rm -f %{buildroot}%{_bindir}/QtWebEngineProcess6
fi
rm -f %{buildroot}%{_qt6_bindir}/testbrowser
rm -rf %{buildroot}%{_prefix}/tests
rm -rf %{buildroot}%{_qt6_archdatadir}/qml/QtWebEngine/TestMockDelegates
rm -f %{buildroot}%{_qt6_archdatadir}/metatypes/*testmockdelegates*
rm -f %{buildroot}%{_qt6_archdatadir}/modules/*TestMockDelegates*
rm -rf %{buildroot}%{_qt6_libdir}/cmake/*TestMockDelegates*
rm -f %{buildroot}%{_qt6_libdir}/pkgconfig/*TestMockDelegates*
rm -f %{buildroot}%{_qt6_archdatadir}/mkspecs/modules/*testmockdelegates*
rm -f %{buildroot}%{_qt6_libdir}/*TestMockDelegates*

pushd %{buildroot}%{_qt6_libdir}
for prl_file in libQt6*.prl ; do
  sed -i -e "/^QMAKE_PRL_BUILD_DIR/d" ${prl_file}
  if [ -f "$(basename ${prl_file} .prl).so" ]; then
    rm -fv "$(basename ${prl_file} .prl).la"
    sed -i -e "/^QMAKE_PRL_LIBS/d" ${prl_file}
  fi
done
popd

%check
%if %{with check}
export QT_QPA_PLATFORM=offscreen
%ctest
%endif

%ldconfig_scriptlets

%files
%license LICENSES/*
%{_qt6_archdatadir}/sbom/%{qt_module}-%{qt_version}.spdx
%{_qt6_libdir}/libQt6WebEngineCore.so.6*
%{_qt6_libdir}/libQt6WebEngineQuick.so.6*
%{_qt6_libdir}/libQt6WebEngineWidgets.so.6*
%{_qt6_libdir}/libQt6Pdf.so.6*
%{_qt6_libdir}/libQt6PdfQuick.so.6*
%{_qt6_libdir}/libQt6PdfWidgets.so.6*
%{_qt6_libexecdir}/QtWebEngineProcess
%{_qt6_libexecdir}/webenginedriver
%{_qt6_libexecdir}/qwebengine_convert_dict
%{_qt6_bindir}/convert-bdic
%{_qt6_archdatadir}/qml/QtWebEngine/
%{_qt6_archdatadir}/qml/QtQuick/Pdf/
%{_qt6_plugindir}/designer/
%{_qt6_datadir}/resources/
%{_qt6_datadir}/translations/qtwebengine_locales/

%files devel
%{_qt6_headerdir}/QtWebEngine/
%{_qt6_headerdir}/QtWebEngineCore/
%{_qt6_headerdir}/QtWebEngineQuick/
%{_qt6_headerdir}/QtWebEngineWidgets/
%{_qt6_headerdir}/QtPdf/
%{_qt6_headerdir}/QtPdfQuick/
%{_qt6_headerdir}/QtPdfWidgets/
%{_qt6_libdir}/libQt6WebEngineCore.so
%{_qt6_libdir}/libQt6WebEngineCore.prl
%{_qt6_libdir}/libQt6WebEngineQuick.so
%{_qt6_libdir}/libQt6WebEngineQuick.prl
%{_qt6_libdir}/libQt6WebEngineQuickDelegatesQml.so
%{_qt6_libdir}/libQt6WebEngineQuickDelegatesQml.prl
%{_qt6_libdir}/libQt6WebEngineWidgets.so
%{_qt6_libdir}/libQt6WebEngineWidgets.prl
%{_qt6_libdir}/libQt6Pdf.so
%{_qt6_libdir}/libQt6Pdf.prl
%{_qt6_libdir}/libQt6PdfQuick.so
%{_qt6_libdir}/libQt6PdfQuick.prl
%{_qt6_libdir}/libQt6PdfWidgets.so
%{_qt6_libdir}/libQt6PdfWidgets.prl
%{_qt6_libdir}/cmake/Qt6BuildInternals/StandaloneTests/QtWebEngineTestsConfig.cmake
%{_qt6_libdir}/cmake/Qt6Qml/QmlPlugins/*.cmake
%dir %{_qt6_libdir}/cmake/Qt6WebEngineCore/
%{_qt6_libdir}/cmake/Qt6WebEngineCore/*.cmake
%dir %{_qt6_libdir}/cmake/Qt6WebEngineCorePrivate/
%{_qt6_libdir}/cmake/Qt6WebEngineCorePrivate/*.cmake
%dir %{_qt6_libdir}/cmake/Qt6WebEngineCoreTools/
%{_qt6_libdir}/cmake/Qt6WebEngineCoreTools/*.cmake
%dir %{_qt6_libdir}/cmake/Qt6WebEngineQuick/
%{_qt6_libdir}/cmake/Qt6WebEngineQuick/*.cmake
%dir %{_qt6_libdir}/cmake/Qt6WebEngineQuickPrivate/
%{_qt6_libdir}/cmake/Qt6WebEngineQuickPrivate/*.cmake
%dir %{_qt6_libdir}/cmake/Qt6WebEngineQuickDelegatesQml/
%{_qt6_libdir}/cmake/Qt6WebEngineQuickDelegatesQml/*.cmake
%dir %{_qt6_libdir}/cmake/Qt6WebEngineWidgets/
%{_qt6_libdir}/cmake/Qt6WebEngineWidgets/*.cmake
%dir %{_qt6_libdir}/cmake/Qt6WebEngineWidgetsPrivate/
%{_qt6_libdir}/cmake/Qt6WebEngineWidgetsPrivate/*.cmake
%dir %{_qt6_libdir}/cmake/Qt6Pdf/
%{_qt6_libdir}/cmake/Qt6Pdf/*.cmake
%dir %{_qt6_libdir}/cmake/Qt6PdfPrivate/
%{_qt6_libdir}/cmake/Qt6PdfPrivate/*.cmake
%dir %{_qt6_libdir}/cmake/Qt6PdfQuick/
%{_qt6_libdir}/cmake/Qt6PdfQuick/*.cmake
%dir %{_qt6_libdir}/cmake/Qt6PdfWidgets/
%{_qt6_libdir}/cmake/Qt6PdfWidgets/*.cmake
%{_qt6_archdatadir}/mkspecs/modules/qt_lib_webengine*.pri
%{_qt6_archdatadir}/mkspecs/modules/qt_lib_pdf*.pri
%{_qt6_libdir}/qt6/metatypes/qt6*_metatypes.json
%{_qt6_libdir}/qt6/modules/*.json
%{_qt6_libdir}/pkgconfig/*.pc

%if 0%{?examples}
%files examples
%{_qt6_examplesdir}/
%endif

%changelog
%autochangelog
