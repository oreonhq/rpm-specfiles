# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 5b2e00eccaf5a4d8c14134ffa0ea8dfd0a35ae1ffc7f8d87fa4305a1ed23cf22
%global qt_major 6
%global majmin 6.11

%global build_ldflags %{build_ldflags} -Wl,-z,stack-size=0x200000

Name: qt6-qtbase
Version: 6.11.2
Release: 3%{?dist}
Summary: Qt6 - QtBase components
License: LGPL-3.0-only OR GPL-2.0-only OR GPL-3.0-only
URL: https://www.qt.io/
Source0: https://download.qt.io/official_releases/qt/%{majmin}/%{version}/submodules/qtbase-everywhere-src-%{version}.tar.xz
Patch:         qt6-qtbase-helper-backtrace-frames.patch

BuildRequires: oreon-rpm-macros
BuildRequires: clang
BuildRequires: /usr/bin/llvm-ar
BuildRequires: gcc
BuildRequires: gcc-c++
BuildRequires: qt6-srpm-macros
BuildRequires: qt6-rpm-macros
BuildRequires: cmake
BuildRequires: ninja-build
BuildRequires: perl
BuildRequires: pkgconfig(zlib)
BuildRequires: pkgconfig(libzstd)
BuildRequires: pkgconfig(libpng)
BuildRequires: pkgconfig(libjpeg)
BuildRequires: pkgconfig(freetype2)
BuildRequires: pkgconfig(fontconfig)
BuildRequires: pkgconfig(harfbuzz)
BuildRequires: pkgconfig(glib-2.0)
BuildRequires: pkgconfig(gtk+-3.0)
BuildRequires: pkgconfig(dbus-1)
BuildRequires: pkgconfig(openssl)
BuildRequires: pkgconfig(krb5-gssapi)
BuildRequires: pkgconfig(libpcre2-16)
BuildRequires: pkgconfig(icu-uc)
BuildRequires: pkgconfig(icu-i18n)
BuildRequires: pkgconfig(libbrotlidec)
BuildRequires: pkgconfig(libb2)
BuildRequires: pkgconfig(double-conversion)
BuildRequires: pkgconfig(sqlite3)
BuildRequires: pkgconfig(libproxy-1.0)
BuildRequires: cups-devel
BuildRequires: pkgconfig(libdrm)
BuildRequires: pkgconfig(gbm)
BuildRequires: pkgconfig(gl)
BuildRequires: pkgconfig(egl)
BuildRequires: pkgconfig(glesv2)
BuildRequires: libglvnd-devel
BuildRequires: pkgconfig(vulkan)
BuildRequires: vulkan-headers
BuildRequires: pkgconfig(libinput)
BuildRequires: pkgconfig(mtdev)
BuildRequires: pkgconfig(tslib)
BuildRequires: pkgconfig(libudev)
BuildRequires: kernel-headers
BuildRequires: pkgconfig(wayland-client)
BuildRequires: pkgconfig(wayland-cursor)
BuildRequires: pkgconfig(wayland-egl)
BuildRequires: pkgconfig(wayland-scanner)
BuildRequires: pkgconfig(xkbcommon)
BuildRequires: pkgconfig(xkbcommon-x11)
BuildRequires: pkgconfig(x11-xcb)
BuildRequires: pkgconfig(xcb)
BuildRequires: pkgconfig(xcb-cursor)
BuildRequires: pkgconfig(xcb-icccm)
BuildRequires: pkgconfig(xcb-image)
BuildRequires: pkgconfig(xcb-keysyms)
BuildRequires: pkgconfig(xcb-randr)
BuildRequires: pkgconfig(xcb-render)
BuildRequires: pkgconfig(xcb-renderutil)
BuildRequires: pkgconfig(xcb-shape)
BuildRequires: pkgconfig(xcb-shm)
BuildRequires: pkgconfig(xcb-sync)
BuildRequires: pkgconfig(xcb-xfixes)
BuildRequires: pkgconfig(xcb-xkb)
BuildRequires: pkgconfig(xcb-glx)
BuildRequires: pkgconfig(xcb-xinput)
BuildRequires: pkgconfig(xcb-util)

Requires: shared-mime-info

%description
Qt6 QtBase module including Core Gui Widgets Network and related libraries.

%package devel
Summary: Development files for %{name}
Requires: %{name}%{?_isa} = %{version}-%{release}
Requires: %{name}-static%{?_isa} = %{version}-%{release}
Requires: pkgconfig(egl)
Requires: pkgconfig(gl)
Requires: pkgconfig(vulkan)
Requires: vulkan-headers
Requires: pkgconfig(xkbcommon)
Requires: pkgconfig(libzstd)
Requires: pkgconfig(zlib)
Provides: pkgconfig(Qt6Core) = %{version}
Provides: pkgconfig(Qt6Gui) = %{version}
Provides: pkgconfig(Qt6Widgets) = %{version}
Provides: pkgconfig(Qt6Network) = %{version}
Provides: pkgconfig(Qt6Test) = %{version}
Provides: pkgconfig(Qt6DBus) = %{version}
Provides: pkgconfig(Qt6Xml) = %{version}
Provides: pkgconfig(Qt6Concurrent) = %{version}
Provides: pkgconfig(Qt6OpenGL) = %{version}
Provides: pkgconfig(Qt6OpenGLWidgets) = %{version}
Provides: pkgconfig(Qt6PrintSupport) = %{version}
Provides: pkgconfig(Qt6Sql) = %{version}

%description devel
Header files and development tools for Qt6 QtBase.

%package private-devel
Summary: Private development files for %{name}
Requires: %{name}-devel%{?_isa} = %{version}-%{release}
Provides: qt6-qtbase-private-devel%{?_isa} = %{version}-%{release}

%description private-devel
Private headers and module metadata for Qt6 QtBase.

%package gui
Summary: Qt6 GUI related libraries
Requires: %{name}%{?_isa} = %{version}-%{release}
Requires: hicolor-icon-theme

%description gui
Qt6 GUI platform plugins and related libraries.


%package static
Summary: Static library files for %{name}
Requires: %{name}-devel%{?_isa} = %{version}-%{release}
Requires: pkgconfig(fontconfig)
Requires: pkgconfig(glib-2.0)
Requires: pkgconfig(libinput)
Requires: pkgconfig(xkbcommon)
Requires: pkgconfig(zlib)

%description static
%{summary}.

%prep
%oreon_sha256
%autosetup -p1 -n qtbase-everywhere-src-%{version}

%build
%cmake_qt6 \
  -DBUILD_WITH_PCH=OFF \
  -DINSTALL_PUBLICBINDIR=%{_bindir} \
  -DINSTALL_TESTSDIR=%{_qt6_archdatadir}/tests \
  -DQT_BUILD_TESTS=ON \
  -DQT_FEATURE_journald=OFF \
  -DQT_FEATURE_libproxy=ON \
  -DQT_FEATURE_openssl_linked=ON \
  -DQT_FEATURE_qmake=ON \
  -DQT_FEATURE_reduce_relocations=OFF \
  -DQT_FEATURE_syslog=ON \
  -DQT_FEATURE_system_sqlite=ON \
  -DQT_FEATURE_vulkan=ON \
  -DQT_FEATURE_xcb=ON \
  -DQT_FEATURE_xcb_glx_plugin=ON \
  -DCMAKE_INTERPROCEDURAL_OPTIMIZATION=ON
%cmake_build

%install
%cmake_install
rm -rf %{buildroot}%{_prefix}/tests
rm -rf %{buildroot}%{_qt6_archdatadir}/tests
rm -f %{buildroot}%{_qt6_bindir}/syslocaleapp
rm -f %{buildroot}%{_qt6_bindir}/socketprocess
rm -f %{buildroot}%{_qt6_bindir}/qcommandlineparser_test_helper
rm -f %{buildroot}%{_qt6_bindir}/paster
rm -f %{buildroot}%{_qt6_bindir}/modal_helper
rm -f %{buildroot}%{_qt6_bindir}/fileWriterProcess
rm -f %{buildroot}%{_qt6_bindir}/echo
rm -f %{buildroot}%{_qt6_bindir}/desktopsettingsaware_helper
rm -f %{buildroot}%{_qt6_bindir}/crashingServer
rm -f %{buildroot}%{_qt6_bindir}/copier
rm -f %{buildroot}%{_qt6_bindir}/clientserver
rm -f %{buildroot}%{_qt6_bindir}/nospace
rm -f "%{buildroot}%{_qt6_bindir}/one space"
rm -f "%{buildroot}%{_qt6_bindir}/two space s"
rm -f %{buildroot}%{_qt6_bindir}/write-read-write
rm -f %{buildroot}%{_qt6_bindir}/test*
rm -f %{buildroot}%{_qt6_bindir}/tst*

mkdir -p %{buildroot}%{_bindir}
for i in qmake6 qtpaths6 androiddeployqt6; do
  [ -e %{buildroot}%{_bindir}/${i} ] || ln %{buildroot}%{_qt6_bindir}/${i} %{buildroot}%{_bindir}/${i}
done

%check
export QT_QPA_PLATFORM=offscreen
export QMAKESPEC=$PWD/mkspecs/linux-clang
exclude='(RunCMake.Sbom|tst_selftests|tst_qmake|tst_moc|tst_rcc|tst_qstandardpaths|tst_qresourceengine|tst_qfilesystemwatcher|tst_qpluginloader|tst_qlibrary|tst_qtextstream|test_build_simple_widget_app_qmake|test_interface|test_add_big_resource|mockplugins|test_plugin_flavor_static|test_plugin_flavor_shared|test_plugin_class_name_testpluginnamelower|test_plugin_class_name_Test0PluginName|test_plugin_class_name_TestPluginNameUpper|test_plugin_class_name_Test_Plugin_Name|test_plugin_class_name__Test_plugin_name|test_import_plugins|test_add_resources_big_resources|tst_qaddpreroutine|test_static_resources|test_generating_cpp_exports|test_widgets_app_deployment|tst_qcolorspace|tst_qdebug|tst_qdialogbuttonbox|tst_qopenglwindow|tst_qimagereader|tst_qicoimageformat|tst_qimage|tst_qpainter|tst_qfont|tst_qfontdatabase|tst_qfontmetrics|tst_qglyphrun|tst_qrawfont|tst_qtextcursor|tst_qtextdocumentlayout|tst_qtextmarkdownimporter|tst_qopenglconfig|tst_qopengl|tst_qx11info|tst_qdnslookup|tst_qfiledialog|tst_qgraphicsproxywidget|tst_qgraphicsview|tst_qapplication|tst_qfontcombobox|tst_qlineedit|tst_qmenubar|tst_qmetaobject|tst_qmetaobject_compat|tst_qopenglwidget|tst_qcomplextext|tst_qsharedmemory|tst_qaccessibility|test_qt_extract_metatypes|test_qt_add_resources_rebuild|test_collecting_plugins|test_standalone_test|tst_qstorageinfo|tst_qfloat16|tst_qnumeric|tst_qdir|tst_qsqltablemodel|tst_qtimer_no_glib|tst_qtimer|tst_qmetatype|tst_qfilesystemmodel|tst_qthread|tst_qthreadstorage|tst_seatv4|tst_wl_reconnect|test_qt_add_ui_.*)'
%ctest --exclude-regex "$exclude"

%files
%license LICENSES/*
%{_bindir}/qmake6
%{_bindir}/qtpaths6
%{_bindir}/androiddeployqt6
%{_libdir}/libQt6Core.so.*
%{_libdir}/libQt6Concurrent.so.*
%{_libdir}/libQt6DBus.so.*
%{_libdir}/libQt6Network.so.*
%{_libdir}/libQt6Sql.so.*
%{_libdir}/libQt6Test.so.*
%{_libdir}/libQt6Xml.so.*
%{_libdir}/libQt6Widgets.so.*
%{_libdir}/libQt6OpenGLWidgets.so.*
%{_libdir}/libQt6PrintSupport.so.*
%{_libdir}/qt6/
%exclude %{_libdir}/qt6/plugins/generic
%exclude %{_libdir}/qt6/plugins/platforms
%exclude %{_libdir}/qt6/plugins/xcbglintegrations
%exclude %{_libdir}/qt6/plugins/imageformats
%exclude %{_libdir}/qt6/plugins/egldeviceintegrations
%exclude %{_libdir}/qt6/plugins/platforminputcontexts
%exclude %{_libdir}/qt6/plugins/platformthemes
%exclude %{_libdir}/qt6/plugins/wayland-*
%exclude %{_libdir}/qt6/metatypes/*private_metatypes.json
%exclude %{_libdir}/qt6/modules/*Private.json

%files gui
%{_libdir}/libQt6Gui.so.*
%{_libdir}/libQt6OpenGL.so.*
%{_libdir}/libQt6XcbQpa.so.*
%{_libdir}/libQt6EglFSDeviceIntegration.so.*
%{_libdir}/libQt6EglFsKmsGbmSupport.so.*
%{_libdir}/libQt6EglFsKmsSupport.so.*
%{_libdir}/libQt6WaylandClient.so.*
%{_libdir}/libQt6WlShellIntegration.so.*
%{_libdir}/qt6/plugins/generic
%{_libdir}/qt6/plugins/platforms
%{_libdir}/qt6/plugins/xcbglintegrations
%{_libdir}/qt6/plugins/imageformats
%{_libdir}/qt6/plugins/egldeviceintegrations
%{_libdir}/qt6/plugins/platforminputcontexts
%{_libdir}/qt6/plugins/platformthemes
%{_libdir}/qt6/plugins/wayland-*

%files devel
%{_includedir}/qt6/
%exclude %{_includedir}/qt6/*/private
%exclude %{_includedir}/qt6/*/*/private
%exclude %{_includedir}/qt6/*/*/*/private
%exclude %{_includedir}/qt6/QtDeviceDiscoverySupport
%exclude %{_includedir}/qt6/QtFbSupport
%exclude %{_includedir}/qt6/QtInputSupport
%exclude %{_includedir}/qt6/QtKmsSupport
%{_libdir}/libQt6*.so
%{_libdir}/libQt6*.prl
%exclude %{_libdir}/libQt6DeviceDiscoverySupport.prl
%exclude %{_libdir}/libQt6FbSupport.prl
%exclude %{_libdir}/libQt6InputSupport.prl
%exclude %{_libdir}/libQt6KmsSupport.prl
%{_libdir}/objects-*/
%{_libdir}/cmake/Qt6*/
%exclude %{_libdir}/cmake/Qt6DeviceDiscoverySupportPrivate
%exclude %{_libdir}/cmake/Qt6FbSupportPrivate
%exclude %{_libdir}/cmake/Qt6InputSupportPrivate
%exclude %{_libdir}/cmake/Qt6KmsSupportPrivate
%{_libdir}/pkgconfig/Qt6*.pc

%files private-devel
%{_includedir}/qt6/*/private
%{_includedir}/qt6/*/*/private
%{_includedir}/qt6/*/*/*/private
%{_libdir}/qt6/metatypes/*private_metatypes.json
%{_libdir}/qt6/modules/*Private.json

%files static
%dir %{_libdir}/cmake/Qt6DeviceDiscoverySupportPrivate
%{_libdir}/cmake/Qt6DeviceDiscoverySupportPrivate/*.cmake
%{_includedir}/qt6/QtDeviceDiscoverySupport
%{_libdir}/libQt6DeviceDiscoverySupport.*a
%{_libdir}/libQt6DeviceDiscoverySupport.prl
%dir %{_libdir}/cmake/Qt6FbSupportPrivate
%{_libdir}/cmake/Qt6FbSupportPrivate/*.cmake
%{_includedir}/qt6/QtFbSupport
%{_libdir}/libQt6FbSupport.*a
%{_libdir}/libQt6FbSupport.prl
%dir %{_libdir}/cmake/Qt6InputSupportPrivate
%{_libdir}/cmake/Qt6InputSupportPrivate/*.cmake
%{_includedir}/qt6/QtInputSupport
%{_libdir}/libQt6InputSupport.*a
%{_libdir}/libQt6InputSupport.prl
%dir %{_libdir}/cmake/Qt6KmsSupportPrivate
%{_libdir}/cmake/Qt6KmsSupportPrivate/*.cmake
%{_includedir}/qt6/QtKmsSupport
%{_libdir}/libQt6KmsSupport.*a
%{_libdir}/libQt6KmsSupport.prl

%changelog
%autochangelog
