# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 2bd001544e1983aded240594d362ea774973ed75573f50ebb664574e31c61c08
%global source1_hash d0d40ba5b894f9fa1e230cbf123120243cb3aa58c85fa563eb88742d97744c2b
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

%global _lto_cflags %{nil}
%bcond_with java

Name: hdf5
Version: 2.3.1
Release:        %{autorelease}
Summary: A general purpose library and file format for storing scientific data
License: BSD-3-Clause
URL: https://www.hdfgroup.org/solutions/hdf5/
Source0: https://github.com/HDFGroup/hdf5/archive/%{version}/hdf5-%{version}.tar.gz

%global so_version 320
%global plugin_dir %{_libdir}/hdf5/plugin

Source1: h5comp
Patch: hdf5-jarname.patch
Patch: hdf5-jni.patch
Patch: hdf5-fmoddir.patch

BuildRequires: oreon-rpm-macros
BuildRequires: clang
BuildRequires: gcc-c++
BuildRequires: cmake
BuildRequires: gcc-gfortran
%if %{with java}
BuildRequires: java-devel
BuildRequires: javapackages-tools
BuildRequires: hamcrest
BuildRequires: junit
BuildRequires: slf4j
%else
Obsoletes:     java-hdf5 < %{version}-%{release}
%endif
BuildRequires: krb5-devel
BuildRequires: perl-interpreter
BuildRequires: openssl-devel
BuildRequires: time
BuildRequires: zlib-devel
BuildRequires: zlib-static
BuildRequires: hostname
BuildRequires: openssh-clients
BuildRequires: libaec-devel
BuildRequires: libaec-static
BuildRequires: git-core

%global _hdf5_compat_version %(v=%{version}; echo ${v%.*})
Provides: %{name} = %{_hdf5_compat_version}
Provides: %{name}%{?_isa} = %{_hdf5_compat_version}

%global with_mpich %{undefined flatpak}
%global with_openmpi 1

%if %{with_mpich}
%global mpi_list mpich
%endif
%if %{with_openmpi}
%global mpi_list %{?mpi_list} openmpi
%endif

%description
HDF5 is a general purpose library and file format for storing scientific data.
HDF5 can store two primary objects: datasets and groups. A dataset is
essentially a multidimensional array of data elements, and a group is a
structure for organizing objects in an HDF5 file. Using these two basic
objects, one can create and store almost any kind of scientific data
structure, such as images, arrays of vectors, and structured and unstructured
grids. You can also mix and match them in HDF5 files according to your needs.

%package devel
Summary: HDF5 development files
Requires: %{name}%{?_isa} = %{version}-%{release}
Requires: libaec-devel%{?_isa}
Requires: zlib-devel%{?_isa}
Requires: gcc-gfortran%{?_isa}

%description devel
HDF5 development headers and libraries.

%if %{with java}
%package -n java-hdf5
Summary: HDF5 java library
Requires: %{name}%{?_isa} = %{version}-%{release}
Requires:  slf4j
Obsoletes: jhdf5 < 3.3.2^

%description -n java-hdf5
HDF5 java library
%endif

%package static
Summary: HDF5 static libraries
Requires: %{name}-devel = %{version}-%{release}

%description static
HDF5 static libraries.

%if %{with_mpich}
%package mpich
Summary: HDF5 mpich libraries
BuildRequires: mpich-devel
Provides: %{name}-mpich = %{_hdf5_compat_version}
Provides: %{name}-mpich%{?_isa} = %{_hdf5_compat_version}

%description mpich
HDF5 parallel mpich libraries

%package mpich-devel
Summary: HDF5 mpich development files
Requires: %{name}-mpich%{?_isa} = %{version}-%{release}
Requires: libaec-devel%{?_isa}
Requires: zlib-devel%{?_isa}
Requires: mpich-devel%{?_isa}

%description mpich-devel
HDF5 parallel mpich development files

%package mpich-static
Summary: HDF5 mpich static libraries
Requires: %{name}-mpich-devel%{?_isa} = %{version}-%{release}
Provides: %{name}-mpich2-static = %{version}-%{release}
Obsoletes: %{name}-mpich2-static < 1.8.11-4

%description mpich-static
HDF5 parallel mpich static libraries
%endif

%if %{with_openmpi}
%package openmpi
Summary: HDF5 openmpi libraries
BuildRequires: openmpi-devel
BuildRequires: make
BuildRequires: ninja-build
Provides: %{name}-openmpi = %{_hdf5_compat_version}
Provides: %{name}-openmpi%{?_isa} = %{_hdf5_compat_version}

%description openmpi
HDF5 parallel openmpi libraries

%package openmpi-devel
Summary: HDF5 openmpi development files
Requires: %{name}-openmpi%{?_isa} = %{version}-%{release}
Requires: libaec-devel%{?_isa}
Requires: zlib-devel%{?_isa}
Requires: openmpi-devel%{?_isa}

%description openmpi-devel
HDF5 parallel openmpi development files

%package openmpi-static
Summary: HDF5 openmpi static libraries
Requires: %{name}-openmpi-devel%{?_isa} = %{version}-%{release}

%description openmpi-static
HDF5 parallel openmpi static libraries
%endif

%prep
%oreon_sha256
echo '%{source1_hash}  %{SOURCE1}' | sha256sum -c -
%autosetup -n %{name}-%{version}%{?snaprel} -p1

%if %{with java}
find . -name "*.jar" -delete
ln -s $(build-classpath hamcrest/core) java/lib/org.hamcrest.jar
ln -s $(build-classpath junit) java/lib/org.junit.jar
ln -s $(build-classpath slf4j/api) java/lib/slf4j-api-2.0.16.jar
ln -s $(build-classpath slf4j/nop) java/lib/ext/slf4j-nop-2.0.16.jar
ln -s $(build-classpath slf4j/simple) java/lib/ext/slf4j-simple-2.0.16.jar
export JAVA_HOME=%{java_home}
%endif

sed -i -e '/^STATIC_AVAILABLE=/s/=.*/=no/' */*/h5[cf]*.in

%conf
%if %{with java}
export JAVA_HOME=%{java_home}
%endif
%global cmake_opts \\\
  -DH5_DEFAULT_PLUGINDIR=%{plugin_dir} \\\
  -DHDF5_BUILD_FORTRAN:BOOL=ON \\\
  -DHDF5_BUILD_HL_LIB:BOOL=ON \\\
  -DHDF5_BUILD_TOOLS:BOOL=ON \\\
  -DHDF5_ENABLE_SZIP_SUPPORT:BOOL=ON \\\
  -DHDF5_ENABLE_ZLIB_SUPPORT:BOOL=ON \\\
  -DBUILD_TESTING:BOOL=ON \\\
%{nil}

export FC=gfortran
mkdir build-serial
pushd build-serial
%cmake .. \
  %{cmake_opts} \
  ${libopt} \
  -DHDF5_BUILD_CPP_LIB:BOOL=ON \
%if %{with java}
%ifnarch %{ix86}
  -DHDF5_BUILD_JAVA:BOOL=ON \
%endif
  -DHDF5_INSTALL_JAR_DIR=%{_jnidir} \
  -DHDF5_INSTALL_JNI_LIB_DIR=%{_lib}/%{name} \
%endif
  -DHDF5_INSTALL_CMAKE_DIR=%{_lib}/cmake/%{name} \
  -DHDF5_INSTALL_DATA_DIR=share/%{name} \
  -DHDF5_INSTALL_LIB_DIR=%{_lib} \
  -DHDF5_INSTALL_MODULE_DIR=%{_fmoddir}
popd

export CC=mpicc
export CXX=mpicxx
export FC=mpif90
for mpi in %{?mpi_list}
do
  mkdir $mpi
  pushd $mpi
  module load mpi/$mpi-%{_arch}
  export FCFLAGS="%{build_fflags} -I$MPI_FORTRAN_MOD_DIR"
  export FFLAGS="%{build_fflags} -I$MPI_FORTRAN_MOD_DIR"
  %cmake .. \
    %{cmake_opts} \
    ${libopt} \
    -DMPIEXEC_MAX_NUMPROCS=4 \
    -DHDF5_ENABLE_PARALLEL:BOOL=ON \
    -DHDF5_INSTALL_LIB_DIR=%{_lib}/$mpi/lib \
    -DHDF5_INSTALL_BIN_DIR=%{_lib}/$mpi/bin \
    -DHDF5_INSTALL_INCLUDE_DIR=include/$mpi-%{_arch} \
    -DHDF5_INSTALL_DATA_DIR=%{_lib}/$mpi/share/%{name} \
    -DHDF5_INSTALL_CMAKE_DIR=%{_lib}/$mpi/lib/cmake/%{name} \
    -DHDF5_INSTALL_MAN_DIR=%{_lib}/$mpi/share/man \
    -DHDF5_INSTALL_MODULE_DIR=%{_fmoddir}/$mpi
  module purge
  popd
done

%build
%if %{with java}
export JAVA_HOME=%{java_home}
%endif

pushd build-serial
%cmake_build
popd

for mpi in %{?mpi_list}
do
  pushd $mpi
  module load mpi/$mpi-%{_arch}
  %cmake_build
  module purge
  popd
done

%install
cd build-serial
%cmake_install
cd -
mkdir -p %{buildroot}%{plugin_dir}
for mpi in %{?mpi_list}
do
  pushd $mpi
  module load mpi/$mpi-%{_arch}
  %cmake_install
  mkdir -p %{buildroot}%{_libdir}/$mpi/hdf5/plugin
  module purge
  popd
done

%ifarch x86_64 ppc64 ia64 s390x sparc64 alpha
sed -i -e s/H5pubconf.h/H5pubconf-64.h/ ${RPM_BUILD_ROOT}%{_includedir}/H5public.h
mv ${RPM_BUILD_ROOT}%{_includedir}/H5pubconf.h \
   ${RPM_BUILD_ROOT}%{_includedir}/H5pubconf-64.h
for x in h5c++ h5cc h5fc
do
  mv ${RPM_BUILD_ROOT}%{_bindir}/${x} \
     ${RPM_BUILD_ROOT}%{_bindir}/${x}-64
  install -m 0755 %SOURCE1 ${RPM_BUILD_ROOT}%{_bindir}/${x}
done
%else
sed -i -e s/H5pubconf.h/H5pubconf-32.h/ ${RPM_BUILD_ROOT}%{_includedir}/H5public.h
mv ${RPM_BUILD_ROOT}%{_includedir}/H5pubconf.h \
   ${RPM_BUILD_ROOT}%{_includedir}/H5pubconf-32.h
for x in h5c++ h5cc h5fc
do
  mv ${RPM_BUILD_ROOT}%{_bindir}/${x} \
     ${RPM_BUILD_ROOT}%{_bindir}/${x}-32
  install -m 0755 %SOURCE1 ${RPM_BUILD_ROOT}%{_bindir}/${x}
done
%endif
mkdir -p %{buildroot}%{_rpmmacrodir}
cat >%{buildroot}%{_rpmmacrodir}/macros.hdf5 <<EOF
%%_hdf5_version %{_hdf5_compat_version}
%%_hdf5_plugin_dir %{plugin_dir}
EOF


%if %{with java}
rm %{buildroot}%{_jnidir}/slf*.jar
%endif
%oreon_autosplit \
  opt:mpich-static:%{_libdir}/mpich/lib/*.a \
  opt:mpich-static:%{_libdir}/mpich/lib/cmake/%{name}/*_static*.cmake \
  opt:mpich-devel:%{_includedir}/mpich-%{_arch} \
  opt:mpich-devel:%{_fmoddir}/mpich \
  opt:mpich-devel:%{_libdir}/mpich/bin/h5cc \
  opt:mpich-devel:%{_libdir}/mpich/bin/h5fc \
  opt:mpich-devel:%{_libdir}/mpich/bin/h5pcc \
  opt:mpich-devel:%{_libdir}/mpich/bin/h5pfc \
  opt:mpich-devel:%{_libdir}/mpich/lib/lib*.so \
  opt:mpich-devel:%{_libdir}/mpich/lib/lib*.settings \
  opt:mpich-devel:%{_libdir}/mpich/lib/cmake \
  opt:mpich-devel:%{_libdir}/mpich/lib/pkgconfig \
  opt:mpich:%{_libdir}/mpich \
  opt:openmpi-static:%{_libdir}/openmpi/lib/*.a \
  opt:openmpi-static:%{_libdir}/openmpi/lib/cmake/%{name}/*_static*.cmake \
  opt:openmpi-devel:%{_includedir}/openmpi-%{_arch} \
  opt:openmpi-devel:%{_fmoddir}/openmpi \
  opt:openmpi-devel:%{_libdir}/openmpi/bin/h5cc \
  opt:openmpi-devel:%{_libdir}/openmpi/bin/h5fc \
  opt:openmpi-devel:%{_libdir}/openmpi/bin/h5pcc \
  opt:openmpi-devel:%{_libdir}/openmpi/bin/h5pfc \
  opt:openmpi-devel:%{_libdir}/openmpi/lib/lib*.so \
  opt:openmpi-devel:%{_libdir}/openmpi/lib/lib*.settings \
  opt:openmpi-devel:%{_libdir}/openmpi/lib/cmake \
  opt:openmpi-devel:%{_libdir}/openmpi/lib/pkgconfig \
  opt:openmpi:%{_libdir}/openmpi \
  opt:java-hdf5:%{_jnidir} \
  opt:java-hdf5:%{_libdir}/cmake/%{name}/*_java*.cmake \
  opt:java-hdf5:%{_libdir}/%{name}/lib%{name}_java.so \
  static:%{_libdir}/*.a \
  static:%{_libdir}/cmake/%{name}/*_static*.cmake \
  devel:%{_rpmmacrodir}/macros.hdf5 \
  devel:%{_bindir}/h5c++* \
  devel:%{_bindir}/h5cc* \
  devel:%{_bindir}/h5fc* \
  devel:%{_libdir}/lib*.settings \
  devel:%{_fmoddir}/*.mod

%check
%ifarch %{ix86} ppc64le s390x
fail=0
%else
fail=1
%endif
cd build-serial
%ctest || exit $fail
cd -
%ifarch %{ix86} ppc64le s390x
fail=0
%else
fail=1
%endif
export OMPI_MCA_rmaps_base_oversubscribe=1
export PRTE_MCA_rmaps_default_mapping_policy=:oversubscribe
export HDF5_ALARM_SECONDS=8000
for mpi in %{?mpi_list}
do
  if [ "$mpi-%{_arch}" != mpich-aarch64 -a "$mpi-%{_arch}" != mpich-ppc64le -a "$mpi-%{_arch}" != mpich-riscv64 ]
  then
    module load mpi/$mpi-%{_arch}
    cd $mpi
    %ctest || exit $fail
    cd -
    module purge
  fi
done

%oreon_files
%license LICENSE
%doc README.md

%oreon_files devel

%oreon_files static

%if %{with java}
%oreon_files -n java-hdf5
%endif

%if %{with_mpich}
%oreon_files mpich
%license LICENSE
%doc README.md

%oreon_files mpich-devel

%oreon_files mpich-static
%endif

%if %{with_openmpi}
%oreon_files openmpi
%license LICENSE
%doc README.md

%oreon_files openmpi-devel

%oreon_files openmpi-static
%endif


%changelog
%autochangelog
