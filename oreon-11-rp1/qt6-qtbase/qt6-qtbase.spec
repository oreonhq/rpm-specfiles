# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash cd837bb9fd631e20439a04eaa0c2f252f19ad92fdf5adf10229d0fbc2fab2d53
%global qt_major 6
%global majmin 6.12

%global build_ldflags %{build_ldflags} -Wl,-z,stack-size=0x200000

Name: qt6-qtbase
Version: 6.12.1
Release: 4%{?dist}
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
  -DQT_FEATURE_rpath=OFF \
  -DQT_FEATURE_syslog=ON \
  -DQT_FEATURE_system_sqlite=ON \
  -DQT_FEATURE_vulkan=ON \
  -DQT_FEATURE_xcb=ON \
  -DQT_FEATURE_xcb_glx_plugin=ON \
  -DCMAKE_C_COMPILER_AR=/usr/bin/llvm-ar \
  -DCMAKE_CXX_COMPILER_AR=/usr/bin/llvm-ar \
  -DCMAKE_INTERPROCEDURAL_OPTIMIZATION=ON
%cmake_build

%install
%cmake_install
cat > %{buildroot}%{_qt6_bindir}/qt.conf << EOF
[Paths]
Prefix=%{_prefix}
HostPrefix=%{_prefix}
Headers=include/qt6
Libraries=%{_lib}
HostLibraries=%{_lib}
ArchData=%{_lib}/qt6
HostArchData=%{_lib}/qt6
Binaries=%{_lib}/qt6/bin
HostBinaries=%{_lib}/qt6/bin
LibraryExecutables=%{_lib}/qt6/libexec
HostLibraryExecutables=%{_lib}/qt6/libexec
Plugins=%{_lib}/qt6/plugins
QmlImports=%{_lib}/qt6/qml
Data=share/qt6
HostData=%{_lib}/qt6
Translations=share/qt6/translations
Documentation=share/doc/qt6
Settings=/etc/xdg
EOF
cp -a %{buildroot}%{_qt6_bindir}/qt.conf %{buildroot}%{_qt6_bindir}/qt6.conf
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

for f in %{buildroot}%{_qt6_bindir}/*6; do
  base=$(basename "$f")
  plain=${base%6}
  if [ -e %{buildroot}%{_qt6_bindir}/$plain ] && [ ! -L %{buildroot}%{_qt6_bindir}/$plain ]; then
    rm -f %{buildroot}%{_qt6_bindir}/$plain
    ln -s $base %{buildroot}%{_qt6_bindir}/$plain
  fi
done

%oreon_autosplit \
  gui:%{_libdir}/libQt6Gui.so.* \
  gui:%{_libdir}/libQt6OpenGL.so.* \
  gui:%{_libdir}/libQt6XcbQpa.so.* \
  gui:%{_libdir}/libQt6EglFSDeviceIntegration.so.* \
  gui:%{_libdir}/libQt6EglFsKmsGbmSupport.so.* \
  gui:%{_libdir}/libQt6EglFsKmsSupport.so.* \
  gui:%{_libdir}/libQt6WaylandClient.so.* \
  gui:%{_libdir}/libQt6WlShellIntegration.so.* \
  gui:%{_libdir}/qt6/plugins/generic \
  gui:%{_libdir}/qt6/plugins/platforms \
  gui:%{_libdir}/qt6/plugins/xcbglintegrations \
  gui:%{_libdir}/qt6/plugins/imageformats \
  gui:%{_libdir}/qt6/plugins/egldeviceintegrations \
  gui:%{_libdir}/qt6/plugins/platforminputcontexts \
  gui:%{_libdir}/qt6/plugins/platformthemes \
  gui:%{_libdir}/qt6/plugins/wayland-* \
  static:%{_libdir}/cmake/Qt6DeviceDiscoverySupportPrivate \
  static:%{_includedir}/qt6/QtDeviceDiscoverySupport \
  static:%{_libdir}/libQt6DeviceDiscoverySupport.* \
  static:%{_libdir}/cmake/Qt6FbSupportPrivate \
  static:%{_includedir}/qt6/QtFbSupport \
  static:%{_libdir}/libQt6FbSupport.* \
  static:%{_libdir}/cmake/Qt6InputSupportPrivate \
  static:%{_includedir}/qt6/QtInputSupport \
  static:%{_libdir}/libQt6InputSupport.* \
  static:%{_libdir}/cmake/Qt6KmsSupportPrivate \
  static:%{_includedir}/qt6/QtKmsSupport \
  static:%{_libdir}/libQt6KmsSupport.* \
  private-devel:%{_includedir}/qt6/*/private \
  private-devel:%{_libdir}/qt6/metatypes/*private_metatypes.json \
  private-devel:%{_libdir}/qt6/modules/*Private.json

main=%{_builddir}/%{name}.files
devel=%{_builddir}/%{name}-devel.files
grep -E '/objects-|\.prl$' "$main" >> "$devel" || true
grep -Ev '/objects-|\.prl$' "$main" > "$main.new"
mv "$main.new" "$main"

%check
export QT_QPA_PLATFORM=offscreen
export QMAKESPEC=$PWD/mkspecs/linux-clang
exclude='(RunCMake.Sbom|tst_selftests|tst_qmake|tst_moc|tst_rcc|tst_qstandardpaths|tst_qresourceengine|tst_qfilesystemwatcher|tst_qpluginloader|tst_qlibrary|tst_qtextstream|test_build_simple_widget_app_qmake|test_interface|test_add_big_resource|mockplugins|test_plugin_flavor_static|test_plugin_flavor_shared|test_plugin_class_name_testpluginnamelower|test_plugin_class_name_Test0PluginName|test_plugin_class_name_TestPluginNameUpper|test_plugin_class_name_Test_Plugin_Name|test_plugin_class_name__Test_plugin_name|test_import_plugins|test_add_resources_big_resources|tst_qaddpreroutine|test_static_resources|test_generating_cpp_exports|test_widgets_app_deployment|tst_qcolorspace|tst_qdebug|tst_qdialogbuttonbox|tst_qopenglwindow|tst_qimagereader|tst_qicoimageformat|tst_qimage|tst_qpainter|tst_qfont|tst_qfontdatabase|tst_qfontmetrics|tst_qglyphrun|tst_qrawfont|tst_qtextcursor|tst_qtextdocumentlayout|tst_qtextmarkdownimporter|tst_qopenglconfig|tst_qopengl|tst_qx11info|tst_qdnslookup|tst_qfiledialog|tst_qgraphicsproxywidget|tst_qgraphicsview|tst_qapplication|tst_qfontcombobox|tst_qlineedit|tst_qmenubar|tst_qmetaobject|tst_qmetaobject_compat|tst_qopenglwidget|tst_qcomplextext|tst_qsharedmemory|tst_qaccessibility|test_qt_extract_metatypes|test_qt_add_resources_rebuild|test_collecting_plugins|test_standalone_test|tst_qstorageinfo|tst_qfloat16|tst_qnumeric|tst_qdir|tst_qsqltablemodel|tst_qtimer_no_glib|tst_qtimer|tst_qchronotimer|tst_qguichronotimer|tst_qguitimer|tst_qsemaphore|tst_qmetatype|tst_qfilesystemmodel|tst_qthread|tst_qthreadstorage|tst_seatv4|tst_wl_reconnect|test_qt_add_ui_.*)'
%ctest --exclude-regex "$exclude"

%oreon_files
%license LICENSES/*

%oreon_files gui

%oreon_files devel

%oreon_files private-devel

%oreon_files static

%changelog
%autochangelog
