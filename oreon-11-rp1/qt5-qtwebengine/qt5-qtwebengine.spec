# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash aeb8839035c5e3d7e9c1bd68ca6c96111db571a88c9446f82373f169b5f75e8c
%global source1_hash 05c17d2facae807577b0b1eeb31bbbb27a02256e7c058f364ede5b67677f3974
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

%global qt_module qtwebengine
%global commit0 a5d11cd6f8c487443c15c7e3a6cd8090b65cb313
%global shortcommit0 a5d11cd
%global commit1 6d29e9cfcfffa7632cc3858ceaf8940677ba9c91

%global __provides_exclude ^lib.*plugin\\.so.*|libv8\\.so$
%global __requires_exclude ^libv8\\.so$
%global __provides_exclude_from ^%{_qt5_plugindir}/.*\\.so$

%define _builddir /tmp/b

%bcond gcc 1

%if ! %{with gcc}
%define _debugsource_template %{nil}
%endif

%bcond system_gn 0

Summary: Qt5 - QtWebEngine components
Name:    qt5-%{qt_module}
Version: 5.15.19
Release: 0.1.20250423git%{shortcommit0}%{?dist}

License: GPL-2.0-only
Url:     https://www.qt.io
Source0: https://github.com/qt/qtwebengine/archive/%{commit0}/qtwebengine-%{commit0}.tar.gz
Source1: https://github.com/qt/qtwebengine-chromium/archive/%{commit1}/qtwebengine-chromium-%{commit1}.tar.gz

Patch0:  qtwebengine-everywhere-src-5.10.0-linux-pri.patch
Patch1:  qtwebengine-5.15.0-lima-driver.patch
Patch2:  qtwebengine-detect-system-ninja.patch
Patch3:  qtwebengine-opensource-src-5.9.0-no-neon.patch
Patch5:  qtwebengine-5.15.16-clang16.patch
Patch6:  qtwebengine-5.15.15-c++17.patch
Patch7:  qtwebengine-system-absl-compat.patch
Patch8:  qtwebengine-icu.patch
Patch24: qtwebengine-everywhere-src-5.11.3-aarch64-new-stat.patch
Patch26: qtwebengine-gcc9-drop-rsp-clobber.patch
Patch27: qtwebengine-5.13-SIOCGSTAMP-compile.patch
Patch1000: qtwebengine-__mulodi4.patch
Patch1001: qtwebengine-everywhere-src-5.11.0-system-nspr-prtime.patch
Patch1002: qtwebengine-5.12-no-static-libstdc++.patch
Patch1003: disable-gpu-when-using-nouveau-boo-1005323.diff
Patch1004: 881ef63.diff
Patch1017: qtwebengine-5.13.0-b4-i686-missing-latomic.patch
Patch1019: chromium-77-aarch64-buildfix.patch
Patch1020: qtwebengine-pdf-compile.patch
Patch1023: qtwebengine-5.15.4-compile.patch
Patch1026: qtwebengine-5.15.15-compile.patch
Patch1027: qtwebengine-5.15.19-compile.patch
Patch1028: qtwebengine-icu79-regexp-nonbmp.patch

BuildRequires: oreon-rpm-macros
BuildRequires: libatomic
BuildRequires: git-core
BuildRequires: nasm
BuildRequires: pkgconfig(re2)
BuildRequires: re2c
BuildRequires: python2
BuildRequires: qt5-qtbase-devel >= 5.15
BuildRequires: qt5-qtbase-private-devel
BuildRequires: make
BuildRequires: yasm
BuildRequires: cups-devel
BuildRequires: gperf
BuildRequires: bison
BuildRequires: flex
BuildRequires: ninja-build
BuildRequires: nodejs
%if %{with system_gn}
BuildRequires: gn
%endif
BuildRequires: ImageMagick
BuildRequires: pkgconfig(libjpeg)
BuildRequires: gcc
BuildRequires: gcc-c++
BuildRequires: pkgconfig(libpci)
BuildRequires: pkgconfig(libpulse)
BuildRequires: pkgconfig(libudev)
BuildRequires: pkgconfig(libavcodec)
BuildRequires: pkgconfig(atk)
BuildRequires: cmake(absl)
BuildRequires: qt5-qtdeclarative-devel >= 5.15
BuildRequires: qt5-qtsvg-devel >= 5.15
BuildRequires: qt5-qtwebchannel-devel >= 5.15
BuildRequires: qt5-qtlocation-devel >= 5.15
BuildRequires: qt5-qtsensors-devel >= 5.15
BuildRequires: qt5-qtquickcontrols2-devel >= 5.15
BuildRequires: qt5-qtquickcontrols2 >= 5.15
BuildRequires: qt5-qttools-devel >= 5.15
BuildRequires: pkgconfig(libdrm)
BuildRequires: pkgconfig(x11)
BuildRequires: pkgconfig(gl)
BuildRequires: pkgconfig(egl)
BuildRequires: pkgconfig(xcomposite)
BuildRequires: pkgconfig(xcursor)
BuildRequires: pkgconfig(xdamage)
BuildRequires: pkgconfig(xext)
BuildRequires: pkgconfig(xfixes)
BuildRequires: pkgconfig(xi)
BuildRequires: pkgconfig(xrandr)
BuildRequires: pkgconfig(xrender)
BuildRequires: pkgconfig(xscrnsaver)
BuildRequires: pkgconfig(xtst)
BuildRequires: pkgconfig(alsa)
BuildRequires: pkgconfig(libcap)
BuildRequires: pkgconfig(dbus-1)
BuildRequires: pkgconfig(expat)
BuildRequires: pkgconfig(fontconfig)
BuildRequires: pkgconfig(freetype2)
BuildRequires: pkgconfig(harfbuzz)
BuildRequires: pkgconfig(libwebp)
BuildRequires: pkgconfig(libwebpdemux)
BuildRequires: pkgconfig(jsoncpp)
BuildRequires: pkgconfig(nspr)
BuildRequires: pkgconfig(nss)
BuildRequires: pkgconfig(opus)
BuildRequires: pkgconfig(protobuf)
BuildRequires: pkgconfig(speex)
BuildRequires: pkgconfig(flac)
BuildRequires: pkgconfig(libxslt)
BuildRequires: pkgconfig(libevent)
BuildRequires: pkgconfig(minizip)
BuildRequires: pkgconfig(vpx)
BuildRequires: pkgconfig(zlib)
BuildRequires: pkgconfig(lcms2)
BuildRequires: pkgconfig(libxml-2.0)
BuildRequires: pkgconfig(xkbfile)
BuildRequires: pkgconfig(absl_config)
BuildRequires: snappy-devel
BuildRequires: libsrtp-devel
BuildRequires: pkgconfig(libva)
BuildRequires: pkgconfig(libva-drm)
BuildRequires: pkgconfig(libva-glx)
BuildRequires: pkgconfig(libva-x11)
BuildRequires: pkgconfig(dri)
BuildRequires: pkgconfig(xkbcommon)
BuildRequires: pkgconfig(poppler-cpp)
# As of 5.5.1, QtWebEngine finds an installed system Qt5WebEngine and uses its
# headers, which prevents it from accessing new APIs
BuildConflicts: pkgconfig(Qt5WebEngineCore)
Requires: nss-softokn-freebl
Requires: nss-softokn
%{?_qt5:Requires: %{_qt5}%{?_isa} = %{_qt5_version}}

%description
Chromium based web rendering engine for Qt5.

%package devel
Summary: Development files for %{name}
Requires: %{name}%{?_isa} = %{version}-%{release}
Requires: qt5-qtbase-devel%{?_isa}
Requires: qt5-qtdeclarative-devel%{?_isa}
%description devel
%{summary}.

%package examples
Summary: Examples for %{name}
Requires: %{name}-devel%{?_isa} = %{version}-%{release}
%description examples
%{summary}.

%prep
%oreon_sha256
echo '%{source1_hash}  %{SOURCE1}' | sha256sum -c -
%setup -q -n qtwebengine-%{commit0}
cd src/3rdparty
tar xf %{SOURCE1} --strip-components=1
cd ../..
%autopatch -p1 -M 1999

cp -f %{_includedir}/absl/base/options.h src/3rdparty/chromium/third_party/abseil-cpp/absl/base/options.h
sed -i -e 's,#define ABSL_OPTION_USE_STD_OPTIONAL 1,#define ABSL_OPTION_USE_STD_OPTIONAL 0,' src/3rdparty/chromium/third_party/abseil-cpp/absl/base/options.h
cat >>src/3rdparty/chromium/third_party/abseil-cpp/absl/base/options.h <<EOF
#define ABSL_OPTION_USE_STD_ANY 1
#define ABSL_OPTION_USE_STD_OPTIONAL 1
#define ABSL_OPTION_USE_STD_VARIANT 1
#define ABSL_OPTION_USE_STD_STRING_VIEW 1
EOF

sed -i -e 's|fatal_linker_warnings = true|fatal_linker_warnings = false|' src/3rdparty/chromium/build/config/compiler/BUILD.gn

cp src/3rdparty/chromium/base/numerics/*_arm_impl.h src/3rdparty/gn/base/numerics/

cp -f %{_includedir}/unicode/* src/3rdparty/chromium/third_party/icu/source/common/unicode/

sed -i 's|$(STRIP)|strip|g' src/core/core_module.pro

%ifarch %{arm}
sed -i -e 's,\$\$QMAKE_CC,gcc,g;s,\$\$QMAKE_CXX,g++,g' src/buildtools/gn.pro
%endif

for i in src/3rdparty/chromium/sandbox/linux/system_headers/*_linux_syscalls.h; do
    echo '#include <asm/unistd.h>' >$i
done

find . -name "*.pro" -o -name "*.pri" |while read r; do
    echo 'QMAKE_CXXFLAGS_GNUCXX14 = -std=gnu++17' >>$r
done

%{_qt5_bindir}/syncqt.pl -version %{version}

%build
export STRIP=strip
export NINJAFLAGS="%{__ninja_common_opts}"
export NINJA_PATH=%{__ninja}
export CXXFLAGS="%{optflags} -std=gnu++17 -fno-delete-null-pointer-checks -Wno-class-memaccess -Wno-packed-not-aligned"

export CXXFLAGS=$(echo "$CXXFLAGS" | sed -e 's/ -g / -g0 /g' -e 's/-gdwarf-4//')
export CXXFLAGS=$(echo "$CXXFLAGS" | sed -e 's/-mfpu=neon /-mfpu=neon-vfpv4 /;s/-mfpu=neon$/-mfpu=neon-vfpv4/')

QMAKE_LFLAGS="%{build_ldflags} -Wl,--as-needed"

QMAKE_EXTRA_ARGS=" -feature-webengine-system-re2 -feature-webengine-system-icu -feature-webengine-system-libwebp -feature-webengine-system-opus -no-feature-webengine-system-ffmpeg \
    -feature-webengine-system-libvpx -feature-webengine-system-glib -feature-webengine-system-minizip -feature-webengine-system-libxml2 -feature-webengine-system-lcms2 \
    -feature-webengine-system-freetype -feature-webengine-system-harfbuzz -feature-webengine-system-png -feature-webengine-system-jpeg -feature-webengine-system-zlib \
    -feature-webengine-system-ninja -feature-webengine-alsa -feature-webengine-kerberos -feature-webengine-geolocation -feature-webengine-proprietary-codecs -feature-webengine-pulseaudio \
    -feature-webengine-spellchecker  -feature-webengine-printing-and-pdf -feature-webengine-qtpdf-support \
    -no-feature-webengine-embedded-build -feature-pdf-v8 -feature-pdf-xfa -verbose"

%if %{with gcc}
export CC=gcc
export CXX=g++
export QMAKE_CC=gcc
export QMAKE_CXX=g++
export QMAKE_XSPEC=linux-g++
export QMAKESPEC=%{_qt5_archdatadir}/mkspecs/${QMAKE_XSPEC}
%else
export CC=clang
export CXX=clang++
export QMAKE_CC=clang
export QMAKE_CXX=clang++
export QMAKE_XSPEC=linux-clang
export QMAKESPEC=%{_qt5_archdatadir}/mkspecs/${QMAKE_XSPEC}
%global optflags %{optflags} -flto=thin
sed -i -e 's|"-Wno-unknown-attributes",|"-Wno-enum-constexpr-conversion",\n      &|' src/3rdparty/chromium/build/config/compiler/BUILD.gn
%endif

mkdir %{_target_platform}
cd %{_target_platform}
mkdir bin
ln -s /usr/bin/python2 bin/python
export PATH="$(pwd)/bin:$PATH"

%ifarch znver1
export NINJAFLAGS="-v -j8"
%else
if [ $(getconf _NPROCESSORS_ONLN) -le 32 ]; then
    export NINJAFLAGS="-v %{_smp_mflags}"
else
    export NINJAFLAGS="-v -j 32"
fi
%endif

%if %{with system_gn}
QMAKE_EXTRA_ARGS+=" -webengine-system-gn"
%endif

%{qmake_qt5} \
%if %{with gcc}
%ifnarch %{arm} %{ix86}
    -spec linux-g++ \
%else
    -spec linux-g++-32 \
%endif
%endif
    QMAKE_LFLAGS="${QMAKE_LFLAGS}" \
    QMAKE_EXTRA_ARGS="${QMAKE_EXTRA_ARGS}" ..

make NINJA_PATH=ninja
cd -

%install
export STRIP=strip
export PATH="$(pwd)/bin:$PATH"
%make_install INSTALL_ROOT=%{buildroot} -C %{_target_platform}

pushd %{buildroot}%{_qt5_libdir}
for prl_file in libQt5*.prl ; do
  sed -i -e "/^QMAKE_PRL_BUILD_DIR/d" ${prl_file}
  if [ -f "$(basename ${prl_file} .prl).so" ]; then
    rm -fv "$(basename ${prl_file} .prl).la"
    sed -i -e "/^QMAKE_PRL_LIBS/d" ${prl_file}
  fi
done
popd

sed -i -e 's,%{version} \${_Qt5WebEngineCore_FIND_VERSION_EXACT},5.15.2 ${_Qt5WebEngineCore_FIND_VERSION},g' %{buildroot}%{_qt5_libdir}/cmake/Qt5WebEngineCore/Qt5WebEngineCoreConfig.cmake
sed -i -e 's,%{version} \${_Qt5WebEngineWidgets_FIND_VERSION_EXACT},5.15.2 ${_Qt5WebEngineWidgets_FIND_VERSION},g' %{buildroot}%{_qt5_libdir}/cmake/Qt5WebEngineWidgets/Qt5WebEngineWidgetsConfig.cmake

mkdir -p %{buildroot}%{_qt5_datadir}/qtwebengine_dictionaries

%oreon_autosplit \
  'skip:%{_qt5_archdatadir}/mkspecs/modules/*' \
  'skip:%{_libdir}/libQt5*.prl' \
  'skip:%{_qt5_plugindir}/designer/*' \
  'examples:%{_qt5_examplesdir}'

%ldconfig_scriptlets

%oreon_files
%license LICENSE.*
%dir %{_qt5_datadir}/qtwebengine_dictionaries

%oreon_files devel
%{_qt5_archdatadir}/mkspecs/modules/*.pri
%{_libdir}/libQt5*.prl
%optional %{_qt5_plugindir}/designer/libqwebengineview.so

%oreon_files examples

%changelog
%autochangelog
