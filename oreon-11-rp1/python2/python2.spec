# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash b62c0e7937551d0cc02b8fd5cb0f544f9405bafc9a54d3808ed4594812edef43
%global source1_hash 02d488e908ceaa793662c3ea17ee9b9259f32782d74705633151c19f5fd05fe5
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

%undefine py_auto_byte_compile

%global _lto_cflags %{nil}

%bcond tests 0

%global docver 2.7.16
%define dirver %(echo %{version} | cut -d. -f1-2)

%define api %{dirver}
%global major 1

%ifarch %{ix86} x86_64 ppc
%bcond valgrind 1
%else
%bcond valgrind 0
%endif

%global __provides_exclude ^pkgconfig\\(python\\)|^python-devel$

Summary:        An interpreted, interactive object-oriented programming language
Name:           python2
Version:        2.7.18
Release:        2%{?dist}
License:        Python-2.0.1
URL:            https://www.python.org/
Source0:        https://www.python.org/ftp/python/%{version}/Python-%{version}.tar.xz
Source1:        https://www.python.org/ftp/python/doc/%{docver}/python-%{docver}-docs-html.tar.bz2
Source2:        bdist_rpm5.py
Source3:        python2.macros
Patch0:         python-2.7.14-module-linkage.patch
Patch1:         python-makeinstall.patch
Patch4:         python-2.7.4-lib64.patch
Patch6:         python-2.7-016-cross-compile-getaddrinfo.patch
Patch10:        python-2.5.1-detect-mandriva.patch
Patch16:        python-2.7.10-plural-fix.patch
Patch23:        python-2.7.1-skip-shm-test.patch
Patch24:        Python-2.7.4-berkeley-db-5.3.patch
Patch25:        python-2.7.4-arch.patch
Patch26:        Python-2.7.4-berkeley-db-5.3-2.patch
Patch32:        python-2.5-cflags.patch
Patch33:        python-2.7.11-clang_olimit.patch
Patch34:        python-2.7.11-rpath_opt.patch
Patch36:        python-2.7.14-clearlinux-opt.patch
Patch37:        python-2.7.14-modules-config.patch
Patch38:        python-2.7.18-openssl4.patch
Patch39:        python-2.7.18-tcl9-openssl4.patch
Patch40:        python-2.7.18-sqlite-omit.patch

BuildRequires:  oreon-rpm-macros
BuildRequires:  autoconf
BuildRequires:  automake
BuildRequires:  libtool
BuildRequires:  make
BuildRequires:  chrpath
BuildRequires:  clang
BuildRequires:  pkgconfig(bzip2)
BuildRequires:  libdb-devel
BuildRequires:  gdbm-devel
BuildRequires:  gmp-devel
BuildRequires:  pkgconfig(readline)
BuildRequires:  pkgconfig(expat)
BuildRequires:  pkgconfig(libffi)
BuildRequires:  pkgconfig(ncursesw)
BuildRequires:  pkgconfig(openssl)
BuildRequires:  pkgconfig(sqlite3)
BuildRequires:  pkgconfig(tcl)
BuildRequires:  pkgconfig(tk)
BuildRequires:  pkgconfig(libtirpc)
BuildRequires:  pkgconfig(libnsl)
%if %{with valgrind}
BuildRequires:  valgrind-devel
BuildRequires: llvm
%endif
BuildConflicts: python-pyxml
Provides:       python(abi) = %{api}
Provides:       %{_bindir}/python2

%description
Python is an interpreted, interactive, object-oriented programming
language often compared to Tcl, Perl, Scheme or Java. Python includes
modules, classes, exceptions, very high level dynamic data types and
dynamic typing. Python supports interfaces to many system calls and
libraries, as well as to various windowing systems (X11, Motif, Tk,
Mac and MFC).

Programmers can write new built-in modules for Python in C or C++.
Python can be used as an extension language for applications that
need a programmable interface. This package contains most of the
standard Python modules, as well as modules for interfacing to the
Tix widget set for Tk and RPM.

Note that documentation for Python is provided in the python-docs
package.

%package libs
Summary:        Shared libraries for Python %{version}

%description libs
This packages contains Python shared object library.  Python is an
interpreted, interactive, object-oriented programming language often
compared to Tcl, Perl, Scheme or Java.

%package devel
Summary:        The libraries and header files needed for Python development
Requires:       %{name} = %{version}-%{release}
Requires:       %{name}-libs = %{version}-%{release}
Requires:       python2-pkg-resources

%description devel
The Python programming language's interpreter can be extended with
dynamically loaded extensions and can be embedded in other programs.
This package contains the header files and libraries needed to do
these types of tasks.

Install python2-devel if you want to develop Python extensions.  The
python package will also need to be installed.  You'll probably also
want to install the python-docs package, which contains Python
documentation.

%package docs
Summary:        Documentation for the Python programming language
Requires:       %{name} = %{version}-%{release}
Requires:       xdg-utils

%description docs
The python-docs package contains documentation on the Python
programming language and interpreter.  The documentation is provided
in ASCII text files and in LaTeX source files.

Install the python-docs package if you'd like to use the documentation
for the Python language.

%package -n tkinter2
Summary:        A graphical user interface for the Python 2.x scripting language
Requires:       %{name} = %{version}-%{release}
Requires:       tcl
Requires:       tk

%description -n tkinter2
The Tkinter (Tk interface) program is an graphical user interface for
the Python 2.x scripting language.

You should install the tkinter2 package if you'd like to use a graphical
user interface for Python 2.x programming.

%package -n tkinter2-apps
Summary:        Various applications written using tkinter 2.x
Requires:       tkinter2 = %{version}-%{release}

%description -n tkinter2-apps
Various applications written using tkinter 2.x.

%package test
Summary:        The self-test suite for the main python2 package
Requires:       %{name} = %{version}-%{release}

%description test
The self-test suite for the Python interpreter.
This is only useful to test Python itself.

%prep
%oreon_sha256
echo '%{source1_hash}  %{SOURCE1}' | sha256sum -c -
%setup -q -n Python-%{version}
%patch -P 0 -p1
%patch -P 1 -p1
%patch -P 4 -p1 -b .lib64
%patch -P 6 -p1
%patch -P 10 -p0
%patch -P 16 -p1 -b .plural-fix
%patch -P 23 -p1
%patch -P 24 -p1 -b .db5~
%patch -P 25 -p1 -b .arch
%patch -P 26 -p1 -b .db5-2
%patch -P 32 -p1
%patch -P 33 -p1
%patch -P 34 -p1
%patch -P 36 -p1
%patch -P 37 -p1 -b .0037~
%patch -P 38 -p1
%patch -P 39 -p1
%patch -P 40 -p1

%if "%{_lib}" != "lib"
sed -i -e 's,^LIB=.*,LIB=%{_lib},' Makefile.pre.in
%endif

mkdir html
tar xf %{SOURCE1} -C html
find html -type d | xargs chmod 755
find html -type f | xargs chmod 644

rm -r Modules/expat || exit 1

for SUBDIR in darwin libffi libffi_arm_wince libffi_msvc libffi_osx ; do
  rm -r Modules/_ctypes/$SUBDIR || exit 1 ;
done

rm -r Modules/zlib || exit 1

find . -type f -print0 | xargs -0 sed -i -e 's@/usr/local/bin/python@/usr/bin/python2@'

sed -i -e 's,env python,python2,g' Parser/asdl_c.py

autoreconf -fi

%build
rm -f Modules/Setup.local
cat > Modules/Setup.local << EOF
linuxaudiodev linuxaudiodev.c
EOF

export OPT="%{optflags} -std=gnu17 -D_GNU_SOURCE -fPIC -fwrapv"
export CCSHARED="-fno-PIE -fPIC"
export CPPFLAGS="$(pkg-config --libs-only-l libffi)"
export LINKCC=%{__cc}
export CC=%{__cc}
export ac_cv_have_long_long_format=yes

%configure \
    --with-threads \
    --with-system-expat \
    --with-system-ffi \
    --enable-unicode=ucs4 \
    --enable-ipv6 \
    --enable-shared \
    --with-pymalloc \
    --without-cxx-main \
    --with-signal-module \
    --with-computed-gotos \
%ifnarch %{ix86}
    --enable-optimizations \
%else
    --disable-optimizations \
%endif
%ifnarch %{ix86}
    --with-lto \
%endif
    --with-dbmliborder=gdbm:ndbm:bdb \
%if %{with valgrind}
    --with-valgrind
%endif

export TMP="/tmp" TMPDIR="/tmp"
%make_build

%if %{with tests}
rm -f %{buildroot}%{_mandir}/man1/python.1*

%check
export TMP="/tmp" TMPDIR="/tmp"

%ifarch %{arm}
%global custom_test -x test_float
%else
%global custom_test ""
%endif
make test TESTOPTS="-w -l -x test_file -x test_file2k -x test_gdb -x test_site -x test_io -x test_distutils -x test_urllib2 -x test_cmath -x test_math -x test_float -x test_strtod -x test_pydoc -x test_ftplib -x test_httplib -x test_poplib -x test_telnetlib -x test_smtplib -x test_asynchat -x test_asyncore -x test_socket -x test_sqlite -x test_hash %{custom_test}"
%endif

%install
mkdir -p %{buildroot}%{_prefix}/lib/python%{dirver}/site-packages

perl -pi -e "/^CC=/ and s/distcc/gcc/" Makefile

echo '[install_scripts]' >setup.cfg
echo 'install_dir='"%{buildroot}/usr/bin" >>setup.cfg

mkdir -p %{buildroot}%{_mandir}
%make_install

cd %{buildroot}%{_libdir}/python%{dirver}/lib-dynload
for i in *_failed.so; do
    [ -e "$i" ] || continue
    mv ${i} ${i/_failed/}
done
cd -

ln -sf libpython%{api}.so.* %{buildroot}/%{_libdir}/libpython%{api}.so

ln -sf ../../libpython%{api}.so %{buildroot}%{_libdir}/python%{dirver}/config; ln -sf ../../libpython%{api}.so .

mv -f %{buildroot}%{_bindir}/smtpd.py %{buildroot}%{_libdir}/python%{dirver}/

cat << EOF > %{buildroot}%{_bindir}/pynche2
#!/bin/bash
exec %{_libdir}/python%{dirver}/site-packages/pynche/pynche
EOF
rm -f Tools/pynche/*.pyw
cp -r Tools/pynche %{buildroot}%{_libdir}/python%{dirver}/site-packages/

chmod 755 %{buildroot}%{_bindir}/pynche2

ln -f Tools/pynche/README Tools/pynche/README.pynche

%if %{with valgrind}
install Misc/valgrind-python.supp -D %{buildroot}%{_libdir}/valgrind/valgrind-python.supp
%endif

mkdir -p %{buildroot}%{_datadir}/applications
cat > %{buildroot}%{_datadir}/applications/oreon-tkinter2.desktop << EOF
[Desktop Entry]
Name=IDLE
Name[ru]=IDLE
Comment=IDE for Python
Comment[ru]=IDE для Python
Exec=%{_bindir}/idle2
Icon=development_environment_section
Terminal=false
Type=Application
Categories=Development;IDE;
EOF

cat > %{buildroot}%{_datadir}/applications/oreon-%{name}-docs.desktop << EOF
[Desktop Entry]
Name=Python documentation
Name[ru]=Документация Python
Comment=Python complete reference
Comment[ru]=Полная документация Python
Exec=%{_bindir}/xdg-open %{_defaultdocdir}/%{name}-docs/index.html
Icon=documentation_section
Terminal=false
Type=Application
Categories=Documentation;
EOF

chmod u+w %{buildroot}%{_libdir}/libpython%{api}.so.1.0
find %{buildroot}%{_libdir}/python%{dirver} -type f -exec sed -i -e "1s|^#! */usr/bin/env python$|#!/usr/bin/python2|" {} +

mkdir -p %{buildroot}%{_rpmmacrodir}
install -m644 %{SOURCE3} %{buildroot}%{_rpmmacrodir}/macros.python2

install -m644 %{SOURCE2} -D %{buildroot}%{_libdir}/python%{dirver}/distutils/command/bdist_rpm5.py

rm -rf \
    %{buildroot}%{_bindir}/python \
    %{buildroot}%{_bindir}/python-config \
    %{buildroot}%{_bindir}/2to3 \
    %{buildroot}%{_libdir}/python%{dirver}/lib2to3

mv %{buildroot}%{_bindir}/pydoc %{buildroot}%{_bindir}/pydoc2
mv %{buildroot}%{_bindir}/idle %{buildroot}%{_bindir}/idle2

%files
%{_rpmmacrodir}/macros.python2
%if "%{_lib}" != "lib"
%dir %{_prefix}/lib/python%{dirver}
%endif
%dir %{_libdir}/python%{dirver}
%{_libdir}/python%{dirver}/*.doc
%{_libdir}/python%{dirver}/*.egg-info
%{_libdir}/python%{dirver}/*.py*
%{_libdir}/python%{dirver}/*.txt
%{_libdir}/python%{dirver}/bsddb
%exclude %{_libdir}/python%{dirver}/bsddb/test
%{_libdir}/python%{dirver}/compiler
%dir %{_libdir}/python%{dirver}/config
%{_libdir}/python%{dirver}/config/Makefile
%{_libdir}/python%{dirver}/ctypes
%exclude %{_libdir}/python%{dirver}/ctypes/test
%{_libdir}/python%{dirver}/curses
%{_libdir}/python%{dirver}/distutils
%exclude %{_libdir}/python%{dirver}/distutils/tests
%{_libdir}/python%{dirver}/email
%exclude %{_libdir}/python%{dirver}/email/test
%{_libdir}/python%{dirver}/encodings
%{_libdir}/python%{dirver}/ensurepip
%{_libdir}/python%{dirver}/hotshot
%{_libdir}/python%{dirver}/importlib
%{_libdir}/python%{dirver}/json
%exclude %{_libdir}/python%{dirver}/json/tests
%{_libdir}/python%{dirver}/lib-dynload
%exclude %{_libdir}/python%{dirver}/lib-dynload/_tkinter.so
%exclude %{_libdir}/python%{dirver}/lib-dynload/_ctypes_test.so
%exclude %{_libdir}/python%{dirver}/lib-dynload/_testcapimodule.so
%{_libdir}/python%{dirver}/logging
%{_libdir}/python%{dirver}/multiprocessing
%{_libdir}/python%{dirver}/plat-linux2
%{_libdir}/python%{dirver}/pydoc_data
%if "%{_lib}" != "lib"
%dir %{_prefix}/lib/python%{dirver}/site-packages
%endif
%dir %{_libdir}/python%{dirver}/site-packages
%{_libdir}/python%{dirver}/site-packages/README
%{_libdir}/python%{dirver}/sqlite3
%exclude %{_libdir}/python%{dirver}/sqlite3/test
%{_libdir}/python%{dirver}/unittest
%exclude %{_libdir}/python%{dirver}/unittest/test
%{_libdir}/python%{dirver}/wsgiref
%{_libdir}/python%{dirver}/xml

%dir %{_includedir}/python%{dirver}
%{_includedir}/python%{dirver}/pyconfig.h

%{_bindir}/python%{dirver}
%{_bindir}/pydoc2
%{_bindir}/python2
%{_mandir}/man*/*
%if %{with valgrind}
%{_libdir}/valgrind/valgrind-python.supp
%endif

%files libs
%{_libdir}/libpython%{api}.so.%{major}*

%files devel
%{_libdir}/libpython*.so
%{_libdir}/pkgconfig/*.pc
%{_includedir}/python%{dirver}
%{_libdir}/python%{dirver}/config/*
%{_bindir}/python%{dirver}-config
%{_bindir}/python2-config
%exclude %{_libdir}/python%{dirver}/config/Makefile
%exclude %{_includedir}/python%{dirver}/pyconfig.h

%files docs
%doc html/*/*
%{_datadir}/applications/oreon-%{name}-docs.desktop

%files -n tkinter2
%dir %{_libdir}/python%{dirver}/lib-tk
%{_libdir}/python%{dirver}/lib-tk/*.py*
%{_libdir}/python%{dirver}/lib-dynload/_tkinter.so
%{_libdir}/python%{dirver}/idlelib
%{_libdir}/python%{dirver}/site-packages/pynche

%files -n tkinter2-apps
%{_bindir}/idle2
%{_bindir}/pynche2
%{_datadir}/applications/oreon-tkinter2.desktop

%files test
%{_libdir}/python%{dirver}/bsddb/test
%{_libdir}/python%{dirver}/ctypes/test
%{_libdir}/python%{dirver}/distutils/tests
%{_libdir}/python%{dirver}/email/test
%{_libdir}/python%{dirver}/json/tests
%{_libdir}/python%{dirver}/sqlite3/test
%{_libdir}/python%{dirver}/unittest/test
%{_libdir}/python%{dirver}/test/
%{_libdir}/python%{dirver}/lib-tk/test/
%{_libdir}/python%{dirver}/lib-dynload/_ctypes_test.so
%{_libdir}/python%{dirver}/lib-dynload/_testcapimodule.so

%changelog
%autochangelog
