# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash b9436b3e1a8be76fbd4823dc884f90596ab7c6ac5e1867a305e66ffccfb31a92

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0

%ifnarch s390x
%global with_hardware 1
%global with_kmsro 1
%global with_radeonsi 1
%global with_spirv_tools 1
%global with_vmware 1
%global with_vulkan_hw 1
%global with_r300 1
%global with_r600 1
%global with_opencl 0
%global with_va 1
%global with_nvk %{with_vulkan_hw}
%if 0%{?with_vulkan_hw}
%global base_vulkan ,amd
%else
%global base_vulkan %{nil}
%endif
%endif

%ifarch aarch64 x86_64
%global with_teflon 1
%endif

%ifarch %{ix86} x86_64
%global with_crocus 1
%global with_iris   1
%if 0%{?with_vulkan_hw}
%global intel_platform_vulkan ,intel,intel_hasvk
%else
%global intel_platform_vulkan %{nil}
%endif
%global with_i915   1
%endif
%ifarch x86_64
%if 0%{?with_vulkan_hw}
%global with_intel_vk_rt 1
%endif
%endif

%ifarch aarch64 x86_64 %{ix86}
%global with_asahi     0
%global with_d3d12     1
%global with_etnaviv   1
%global with_lima      1
%global with_tegra     1
%global with_vc4       1
%global with_v3d       1
%global with_freedreno 1
%global with_panfrost  0
%if 0%{?with_asahi}
%if 0%{?with_vulkan_hw}
%global asahi_platform_vulkan ,asahi
%else
%global asahi_platform_vulkan %{nil}
%endif
%endif
%if 0%{?with_vulkan_hw}
%global extra_platform_vulkan ,broadcom,freedreno,panfrost,imagination
%else
%global extra_platform_vulkan %{nil}
%endif
%endif

%global with_libunwind 1
%global with_lmsensors 1
%global with_virtio    1
%global with_vulkan_layers_anti_lag 1

%if %{with bootstrap}
%global with_va 0
%global with_libunwind 0
%global with_opencl 0
%global with_spirv_tools 0
%global with_nvk 0
%global with_asahi 0
%global with_panfrost 0
%global with_teflon 0
%global with_vulkan_hw 0
%global with_intel_vk_rt 0
%global asahi_platform_vulkan %{nil}
%global intel_platform_vulkan %{nil}
%global extra_platform_vulkan %{nil}
%global base_vulkan %{nil}
%global vulkan_drivers swrast
%endif

%ifarch %{valgrind_arches}
%bcond_without valgrind
%else
%bcond_with valgrind
%endif

%if 0%{?with_nvk}
%global vk_nouveau ,nouveau
%else
%global vk_nouveau %{nil}
%endif
%if 0%{?with_virtio}
%global vk_virtio ,virtio
%else
%global vk_virtio %{nil}
%endif
%if 0%{?with_d3d12}
%global vk_d3d12 ,microsoft-experimental
%else
%global vk_d3d12 %{nil}
%endif
%global vulkan_drivers swrast%{?base_vulkan}%{?intel_platform_vulkan}%{?asahi_platform_vulkan}%{?extra_platform_vulkan}%{?vk_nouveau}%{?vk_virtio}%{?vk_d3d12}

%global with_clc 0
%if 0%{?with_opencl} || 0%{?with_nvk} || 0%{?with_asahi} || 0%{?with_panfrost} || 0%{?with_crocus} || 0%{?with_iris} || 0%{?with_vulkan_hw}
%global with_clc 1
%endif

%global _lto_cflags %nil

Name:           mesa
Summary:        Mesa graphics libraries
Version:        26.2.6
Release:        2%{?dist}
License:        MIT AND BSD-3-Clause AND SGI-B-2.0
URL:            https://mesa3d.org

%global ver %{gsub %version ~ -}

Source0:        https://archive.mesa3d.org/mesa-%{ver}.tar.xz
Source1:        Mesa-MLAA-License-Clarification-Email.txt

%if 0%{?with_nvk}
Source10:       https://static.crates.io/crates/paste/1.0.14/download#/paste-1.0.14.tar.gz
Source11:       https://static.crates.io/crates/proc-macro2/1.0.86/download#/proc-macro2-1.0.86.tar.gz
Source12:       https://static.crates.io/crates/quote/1.0.35/download#/quote-1.0.35.tar.gz
Source13:       https://static.crates.io/crates/rustc-hash/2.1.1/download#/rustc-hash-2.1.1.tar.gz
Source14:       https://static.crates.io/crates/syn/2.0.87/download#/syn-2.0.87.tar.gz
Source15:       https://static.crates.io/crates/unicode-ident/1.0.12/download#/unicode-ident-1.0.12.tar.gz
%endif

BuildRequires:  oreon-rpm-macros
BuildRequires:  meson >= 1.3.0
BuildRequires:  gcc
BuildRequires:  gcc-c++
BuildRequires:  gettext
%if 0%{?with_hardware}
BuildRequires:  kernel-headers
BuildRequires:  systemd-devel
%endif
BuildRequires:  pkgconfig(libdrm) >= 2.4.133
%if 0%{?with_libunwind}
BuildRequires:  pkgconfig(libunwind)
%endif
BuildRequires:  pkgconfig(expat)
BuildRequires:  pkgconfig(zlib) >= 1.2.3
BuildRequires:  pkgconfig(libzstd)
BuildRequires:  pkgconfig(wayland-scanner)
BuildRequires:  pkgconfig(wayland-protocols) >= 1.41
BuildRequires:  pkgconfig(wayland-client) >= 1.11
BuildRequires:  pkgconfig(wayland-server) >= 1.11
BuildRequires:  pkgconfig(wayland-egl-backend) >= 3
BuildRequires:  pkgconfig(libdisplay-info)
BuildRequires:  pkgconfig(x11)
BuildRequires:  pkgconfig(xext)
BuildRequires:  pkgconfig(xdamage) >= 1.1
BuildRequires:  pkgconfig(xfixes)
BuildRequires:  pkgconfig(xcb-glx) >= 1.8.1
BuildRequires:  pkgconfig(xxf86vm)
BuildRequires:  pkgconfig(xcb)
BuildRequires:  pkgconfig(x11-xcb)
BuildRequires:  pkgconfig(xcb-dri2) >= 1.8
BuildRequires:  pkgconfig(xcb-dri3)
BuildRequires:  pkgconfig(xcb-present)
BuildRequires:  pkgconfig(xcb-shm)
BuildRequires:  pkgconfig(xcb-sync)
BuildRequires:  pkgconfig(xshmfence) >= 1.1
BuildRequires:  pkgconfig(dri2proto) >= 2.8
BuildRequires:  pkgconfig(glproto) >= 1.4.14
BuildRequires:  pkgconfig(xcb-xfixes)
BuildRequires:  pkgconfig(xcb-randr)
BuildRequires:  pkgconfig(xrandr) >= 1.3
BuildRequires:  bison
BuildRequires:  flex
%if 0%{?with_lmsensors}
BuildRequires:  lm_sensors-devel
%endif
%if 0%{?with_va}
BuildRequires:  pkgconfig(libva) >= 0.38.0
%endif
%if 0%{?with_spirv_tools}
BuildRequires:  pkgconfig(SPIRV-Tools)
%endif
BuildRequires:  pkgconfig(libelf)
BuildRequires:  pkgconfig(libglvnd) >= 1.3.2
BuildRequires:  llvm-devel >= 7.0.0
%if 0%{?with_teflon}
BuildRequires:  flatbuffers-devel
BuildRequires:  flatbuffers-compiler
BuildRequires:  xtensor-devel
%endif
%if 0%{?with_clc}
BuildRequires:  clang-devel
BuildRequires:  pkgconfig(LLVMSPIRVLib)
%endif
%if 0%{?with_opencl}
BuildRequires:  libclc
%endif
%if 0%{?with_opencl} || 0%{?with_nvk}
BuildRequires:  bindgen
BuildRequires:  cargo-rpm-macros
%endif
%if 0%{?with_opencl}
BuildRequires:  libstdc++-static
%endif
%if 0%{?with_nvk}
BuildRequires:  cbindgen
%endif
%if %{with valgrind}
BuildRequires:  pkgconfig(valgrind)
%endif
BuildRequires:  python3-devel
BuildRequires:  python3-mako
BuildRequires:  python3-pycparser
BuildRequires:  python3-pyyaml
BuildRequires:  python3-packaging
BuildRequires:  vulkan-headers
BuildRequires:  glslang
%if 0%{?with_vulkan_hw}
BuildRequires:  pkgconfig(vulkan)
%endif
%if 0%{?with_d3d12}
BuildRequires:  pkgconfig(DirectX-Headers) >= 1.619.1
%endif

%description
%{summary}.

%package filesystem
Summary:        Mesa driver filesystem
Provides:       mesa-dri-filesystem = %{?epoch:%{epoch}:}%{version}-%{release}
Obsoletes:      mesa-omx-drivers < %{?epoch:%{epoch}:}%{version}-%{release}
Obsoletes:      mesa-libd3d < %{?epoch:%{epoch}:}%{version}-%{release}
Obsoletes:      mesa-libd3d-devel < %{?epoch:%{epoch}:}%{version}-%{release}
Obsoletes:      mesa-vdpau-drivers < %{?epoch:%{epoch}:}%{version}-%{release}

%description filesystem
%{summary}.

%package libGL
Summary:        Mesa libGL runtime libraries
Requires:       libglvnd-glx%{?_isa} >= 1:1.3.2
Requires:       %{name}-dri-drivers%{?_isa} = %{?epoch:%{epoch}:}%{version}-%{release}
Obsoletes:      %{name}-libOSMesa < 25.1.0~rc2-1

%description libGL
%{summary}.

%package libGL-devel
Summary:        Mesa libGL development package
Requires:       (%{name}-libGL%{?_isa} = %{?epoch:%{epoch}:}%{version}-%{release} if %{name}-libGL%{?_isa})
Requires:       libglvnd-devel%{?_isa} >= 1:1.3.2
Provides:       libGL-devel = %{?epoch:%{epoch}:}%{version}-%{release}
Provides:       libGL-devel%{?_isa} = %{?epoch:%{epoch}:}%{version}-%{release}
Recommends:     gl-manpages
Obsoletes:      %{name}-libOSMesa-devel < 25.1.0~rc2-1

%description libGL-devel
%{summary}.

%package libEGL
Summary:        Mesa libEGL runtime libraries
Requires:       libglvnd-egl%{?_isa} >= 1:1.3.2
Requires:       %{name}-libgbm%{?_isa} = %{?epoch:%{epoch}:}%{version}-%{release}
Requires:       %{name}-dri-drivers%{?_isa} = %{?epoch:%{epoch}:}%{version}-%{release}

%description libEGL
%{summary}.

%package libEGL-devel
Summary:        Mesa libEGL development package
Requires:       (%{name}-libEGL%{?_isa} = %{?epoch:%{epoch}:}%{version}-%{release} if %{name}-libEGL%{?_isa})
Requires:       libglvnd-devel%{?_isa} >= 1:1.3.2
Requires:       %{name}-khr-devel%{?_isa}
Provides:       libEGL-devel = %{?epoch:%{epoch}:}%{version}-%{release}
Provides:       libEGL-devel%{?_isa} = %{?epoch:%{epoch}:}%{version}-%{release}

%description libEGL-devel
%{summary}.

%package dri-drivers
Summary:        Mesa-based DRI drivers
Requires:       %{name}-filesystem%{?_isa} = %{?epoch:%{epoch}:}%{version}-%{release}
Requires:       %{name}-libgbm%{?_isa} = %{?epoch:%{epoch}:}%{version}-%{release}
Obsoletes:      %{name}-libglapi < 25.0.0~rc2-1
Obsoletes:      %{name}-va-drivers < 26.0.0-5
Provides:       %{name}-va-drivers = %{?epoch:%{epoch}:}%{version}-%{release}
Provides:       %{name}-va-drivers%{?_isa} = %{?epoch:%{epoch}:}%{version}-%{release}
Obsoletes:      %{name}-vaapi-drivers < 22.2.0-5

%description dri-drivers
%{summary}.

%package libgbm
Summary:        Mesa gbm runtime library
Provides:       libgbm = %{?epoch:%{epoch}:}%{version}-%{release}
Provides:       libgbm%{?_isa} = %{?epoch:%{epoch}:}%{version}-%{release}
Recommends:     %{name}-dri-drivers%{?_isa} = %{?epoch:%{epoch}:}%{version}-%{release}
Requires:       (%{name}-dri-drivers%{?_isa} = %{?epoch:%{epoch}:}%{version}-%{release} if %{name}-dri-drivers%{?_isa})

%description libgbm
%{summary}.

%package libgbm-devel
Summary:        Mesa libgbm development package
Requires:       %{name}-libgbm%{?_isa} = %{?epoch:%{epoch}:}%{version}-%{release}
Provides:       libgbm-devel = %{?epoch:%{epoch}:}%{version}-%{release}
Provides:       libgbm-devel%{?_isa} = %{?epoch:%{epoch}:}%{version}-%{release}

%description libgbm-devel
%{summary}.

%if 0%{?with_opencl}
%package libOpenCL
Summary:        Mesa OpenCL runtime library
Requires:       (ocl-icd%{?_isa} or OpenCL-ICD-Loader%{?_isa})
Requires:       libclc-spirv%{?_isa}
Requires:       %{name}-libgbm%{?_isa} = %{?epoch:%{epoch}:}%{version}-%{release}
Requires:       opencl-filesystem

%description libOpenCL
%{summary}.

%package libOpenCL-devel
Summary:        Mesa OpenCL development package
Requires:       %{name}-libOpenCL%{?_isa} = %{?epoch:%{epoch}:}%{version}-%{release}

%description libOpenCL-devel
%{summary}.
%endif

%if 0%{?with_teflon}
%package libTeflon
Summary:        Mesa TensorFlow Lite delegate

%description libTeflon
%{summary}.
%endif

%if 0%{?with_d3d12}
%package dxil-devel
Summary:        Mesa SPIR-V to DXIL binary
Requires:       %{name}-filesystem%{?_isa} = %{?epoch:%{epoch}:}%{version}-%{release}

%description dxil-devel
Development tools for translating SPIR-V shader code to DXIL for Direct3D 12
%endif

%package vulkan-drivers
Summary:        Mesa Vulkan drivers
Requires:       vulkan%{_isa}
Requires:       %{name}-filesystem%{?_isa} = %{?epoch:%{epoch}:}%{version}-%{release}
Obsoletes:      mesa-vulkan-devel < %{?epoch:%{epoch}:}%{version}-%{release}
Obsoletes:      VK_hdr_layer < 1

%description vulkan-drivers
The drivers with support for the Vulkan API.

%prep
%oreon_sha256

%autosetup -n %{name}-%{ver} -p1
cp %{SOURCE1} docs/

%if 0%{?with_nvk}
mkdir subprojects/packagecache/
tar -xf %{SOURCE10} -C subprojects/packagecache/
tar -xf %{SOURCE11} -C subprojects/packagecache/
tar -xf %{SOURCE12} -C subprojects/packagecache/
tar -xf %{SOURCE13} -C subprojects/packagecache/
tar -xf %{SOURCE14} -C subprojects/packagecache/
tar -xf %{SOURCE15} -C subprojects/packagecache/
for d in subprojects/packagecache/*-*; do
    echo '{"files":{}}' > $d/.cargo-checksum.json
done
cat > Cargo.toml <<_EOF
[package]
name = "mesa"
version = "%{ver}"
edition = "2021"

[lib]
path = "src/nouveau/nil/lib.rs"

# only direct dependencies need to be listed here
[dependencies]
paste = "$(grep ^directory subprojects/paste*.wrap | sed 's|.*-||')"
syn = { version = "$(grep ^directory subprojects/syn*.wrap | sed 's|.*-||')", features = ["clone-impls"] }
rustc-hash = "$(grep ^directory subprojects/rustc-hash*.wrap | sed 's|.*-||')"
_EOF
%cargo_prep -v subprojects/packagecache
%endif


%build
export RUSTFLAGS="%build_rustflags"
%if 0%{?with_nvk}
rewrite_wrap_file() {
  sed -e "/source.*/d" -e "s/^directory = ${1}-.*/directory = $(basename ${MESON_PACKAGE_CACHE_DIR:-subprojects/packagecache}/${1}-*)/" -i subprojects/${1}*.wrap
}

rewrite_wrap_file proc-macro2
rewrite_wrap_file quote
rewrite_wrap_file syn
rewrite_wrap_file unicode-ident
rewrite_wrap_file paste
rewrite_wrap_file rustc-hash
%endif

%meson \
  -Dplatforms=x11,wayland \
%if 0%{?with_hardware}
%if 0%{?with_r300}
%global gd_r300 ,r300
%endif
%if 0%{?with_crocus}
%global gd_crocus ,crocus
%endif
%if 0%{?with_i915}
%global gd_i915 ,i915
%endif
%if 0%{?with_iris}
%global gd_iris ,iris
%endif
%if 0%{?with_vmware}
%global gd_svga ,svga
%endif
%if 0%{?with_radeonsi}
%global gd_radeonsi ,radeonsi
%endif
%if 0%{?with_r600}
%global gd_r600 ,r600
%endif
%if 0%{?with_asahi}
%global gd_asahi ,asahi
%endif
%if 0%{?with_freedreno}
%global gd_freedreno ,freedreno
%endif
%if 0%{?with_etnaviv}
%global gd_etnaviv ,etnaviv
%endif
%if 0%{?with_tegra}
%global gd_tegra ,tegra
%endif
%if 0%{?with_vc4}
%global gd_vc4 ,vc4
%endif
%if 0%{?with_v3d}
%global gd_v3d ,v3d
%endif
%if 0%{?with_lima}
%global gd_lima ,lima
%endif
%if 0%{?with_panfrost}
%global gd_panfrost ,panfrost
%endif
%if 0%{?with_vulkan_hw}
%global gd_zink ,zink
%endif
%if 0%{?with_d3d12}
%global gd_d3d12 ,d3d12
%endif
%if 0%{?with_teflon}
%global gd_teflon ,ethosu,rocket
%endif
  -Dgallium-drivers=llvmpipe,virgl,nouveau%{?gd_r300}%{?gd_crocus}%{?gd_i915}%{?gd_iris}%{?gd_svga}%{?gd_radeonsi}%{?gd_r600}%{?gd_asahi}%{?gd_freedreno}%{?gd_etnaviv}%{?gd_tegra}%{?gd_vc4}%{?gd_v3d}%{?gd_lima}%{?gd_panfrost}%{?gd_zink}%{?gd_d3d12}%{?gd_teflon} \
%else
  -Dgallium-drivers=llvmpipe,virgl \
%endif
%if 0%{?with_va}
  -Dgallium-va=enabled \
%else
  -Dgallium-va=disabled \
%endif
  -Dgallium-mediafoundation=disabled \
%if 0%{?with_teflon}
  -Dteflon=true \
%else
  -Dteflon=false \
%endif
%if 0%{?with_opencl}
  -Dgallium-rusticl=true \
%endif
  -Dvulkan-drivers=%{?vulkan_drivers} \
%if 0%{?with_vulkan_layers_anti_lag}
  -Dvulkan-layers=device-select,anti-lag \
%else
  -Dvulkan-layers=device-select \
%endif
  -Dgles1=enabled \
  -Dgles2=enabled \
  -Dopengl=true \
  -Dgbm=enabled \
  -Dglx=dri \
  -Degl=enabled \
  -Dglvnd=enabled \
%if 0%{?with_intel_vk_rt}
  -Dintel-rt=enabled \
%else
  -Dintel-rt=disabled \
%endif
  -Dmicrosoft-clc=disabled \
  -Dllvm=enabled \
  -Dshared-llvm=enabled \
  -Dvalgrind=%{?with_valgrind:enabled}%{!?with_valgrind:disabled} \
  -Dbuild-tests=false \
%if !0%{?with_libunwind}
  -Dlibunwind=disabled \
%endif
%if !0%{?with_lmsensors}
  -Dlmsensors=disabled \
%endif
  -Dandroid-libbacktrace=disabled \
%ifarch %{ix86}
  -Dglx-read-only-text=true \
%endif
%if 0%{?with_spirv_tools}
  -Dspirv-tools=enabled \
%else
  -Dspirv-tools=disabled \
%endif
  %{nil}
%meson_build

%if 0%{?with_nvk}
%cargo_license_summary
%{cargo_license} > LICENSE.dependencies
%endif

%install
%meson_install

rm -vf %{buildroot}%{_libdir}/libGLX_mesa.so
rm -vf %{buildroot}%{_libdir}/libEGL_mesa.so
rm -vf %{buildroot}%{_libdir}/libGLES*

%if ! 0%{?with_asahi}
rm -vf %{buildroot}%{_libdir}/dri/apple_dri.so
%endif

ln -s libGLX_mesa.so.0 %{buildroot}%{_libdir}/libGLX_system.so.0

%files filesystem
%doc docs/Mesa-MLAA-License-Clarification-Email.txt
%dir %{_libdir}/dri
%dir %{_datadir}/drirc.d

%files libGL
%{_libdir}/libGLX_mesa.so.0*
%{_libdir}/libGLX_system.so.0*
%files libGL-devel
%dir %{_includedir}/GL
%dir %{_includedir}/GL/internal
%{_includedir}/GL/internal/dri_interface.h
%{_libdir}/pkgconfig/dri.pc

%files libEGL
%{_datadir}/glvnd/egl_vendor.d/50_mesa.json
%{_libdir}/libEGL_mesa.so.0*
%files libEGL-devel
%dir %{_includedir}/EGL
%{_includedir}/EGL/eglext_angle.h
%{_includedir}/EGL/eglmesaext.h

%files libgbm
%{_libdir}/libgbm.so.1
%{_libdir}/libgbm.so.1.*
%files libgbm-devel
%{_libdir}/libgbm.so
%{_includedir}/gbm.h
%{_includedir}/gbm_backend_abi.h
%{_libdir}/pkgconfig/gbm.pc

%if 0%{?with_teflon}
%files libTeflon
%{_libdir}/libteflon.so
%endif

%if 0%{?with_opencl}
%files libOpenCL
%{_libdir}/libRusticlOpenCL.so.*
%{_sysconfdir}/OpenCL/vendors/rusticl.icd

%files libOpenCL-devel
%{_libdir}/libRusticlOpenCL.so
%endif

%files dri-drivers
%{_datadir}/drirc.d/00-mesa-defaults.conf
%{_libdir}/libgallium-*.so
%{_libdir}/gbm/dri_gbm.so
%{_libdir}/dri/kms_swrast_dri.so
%{_libdir}/dri/libdril_dri.so
%{_libdir}/dri/swrast_dri.so
%{_libdir}/dri/virtio_gpu_dri.so
%{_datadir}/drirc.d/00-virtio_gpu-defaults.conf

%if 0%{?with_hardware}
%if 0%{?with_r300}
%{_libdir}/dri/r300_dri.so
%{_datadir}/drirc.d/00-r300-defaults.conf
%endif
%if 0%{?with_radeonsi}
%if 0%{?with_r600}
%{_libdir}/dri/r600_dri.so
%{_datadir}/drirc.d/00-r600-defaults.conf
%endif
%{_libdir}/dri/radeonsi_dri.so
%{_datadir}/drirc.d/00-radeonsi-defaults.conf
%endif
%ifarch %{ix86} x86_64
%{_libdir}/dri/crocus_dri.so
%{_datadir}/drirc.d/00-crocus-defaults.conf
%{_libdir}/dri/iris_dri.so
%{_datadir}/drirc.d/00-iris-defaults.conf
%if 0%{?with_i915}
%{_libdir}/dri/i915_dri.so
%endif
%endif
%ifnarch s390x
%if 0%{?with_asahi}
%{_libdir}/dri/apple_dri.so
%{_libdir}/dri/asahi_dri.so
%{_datadir}/drirc.d/00-asahi-defaults.conf
%endif
%if 0%{?with_d3d12}
%{_libdir}/dri/d3d12_dri.so
%{_datadir}/drirc.d/00-d3d12-defaults.conf
%endif
%{_libdir}/dri/ingenic-drm_dri.so
%{_libdir}/dri/imx-drm_dri.so
%{_libdir}/dri/imx-lcdif_dri.so
%{_libdir}/dri/kirin_dri.so
%{_libdir}/dri/komeda_dri.so
%{_libdir}/dri/mali-dp_dri.so
%{_libdir}/dri/mcde_dri.so
%{_libdir}/dri/mxsfb-drm_dri.so
%{_libdir}/dri/rcar-du_dri.so
%{_libdir}/dri/stm_dri.so
%endif
%if 0%{?with_vc4}
%{_libdir}/dri/vc4_dri.so
%endif
%if 0%{?with_v3d}
%{_libdir}/dri/v3d_dri.so
%{_datadir}/drirc.d/00-v3d-defaults.conf
%endif
%if 0%{?with_freedreno}
%{_libdir}/dri/kgsl_dri.so
%{_libdir}/dri/msm_dri.so
%{_datadir}/drirc.d/00-msm-defaults.conf
%endif
%if 0%{?with_etnaviv}
%{_libdir}/dri/etnaviv_dri.so
%endif
%if 0%{?with_tegra}
%{_libdir}/dri/tegra_dri.so
%endif
%if 0%{?with_lima}
%{_libdir}/dri/lima_dri.so
%endif
%if 0%{?with_panfrost}
%{_libdir}/dri/panfrost_dri.so
%{_libdir}/dri/panthor_dri.so
%{_datadir}/drirc.d/00-panfrost-defaults.conf
%endif
%{_libdir}/dri/nouveau_dri.so
%if 0%{?with_vmware}
%{_libdir}/dri/vmwgfx_dri.so
%{_datadir}/drirc.d/00-vmwgfx-defaults.conf
%endif
%endif
%if 0%{?with_kmsro}
%{_libdir}/dri/armada-drm_dri.so
%{_libdir}/dri/exynos_dri.so
%{_libdir}/dri/gm12u320_dri.so
%{_libdir}/dri/hdlcd_dri.so
%{_libdir}/dri/hx8357d_dri.so
%{_libdir}/dri/ili9163_dri.so
%{_libdir}/dri/ili9225_dri.so
%{_libdir}/dri/ili9341_dri.so
%{_libdir}/dri/ili9486_dri.so
%{_libdir}/dri/imx-dcss_dri.so
%{_libdir}/dri/mediatek_dri.so
%{_libdir}/dri/meson_dri.so
%{_libdir}/dri/mi0283qt_dri.so
%{_libdir}/dri/panel-mipi-dbi_dri.so
%{_libdir}/dri/pl111_dri.so
%{_libdir}/dri/repaper_dri.so
%{_libdir}/dri/rockchip_dri.so
%{_libdir}/dri/rzg2l-du_dri.so
%{_libdir}/dri/ssd130x_dri.so
%{_libdir}/dri/st7586_dri.so
%{_libdir}/dri/st7735r_dri.so
%{_libdir}/dri/sti_dri.so
%{_libdir}/dri/sun4i-drm_dri.so
%{_libdir}/dri/udl_dri.so
%{_libdir}/dri/vkms_dri.so
%{_libdir}/dri/zynqmp-dpsub_dri.so
%endif
%if 0%{?with_vulkan_hw}
%{_libdir}/dri/zink_dri.so
%{_datadir}/drirc.d/00-zink-defaults.conf
%endif
%if 0%{?with_va}
%{_libdir}/dri/nouveau_drv_video.so
%if 0%{?with_r600}
%{_libdir}/dri/r600_drv_video.so
%endif
%if 0%{?with_radeonsi}
%{_libdir}/dri/radeonsi_drv_video.so
%endif
%if 0%{?with_d3d12}
%{_libdir}/dri/d3d12_drv_video.so
%endif
%{_libdir}/dri/virtio_gpu_drv_video.so
%endif

%if 0%{?with_d3d12}
%files dxil-devel
%{_bindir}/spirv2dxil
%{_libdir}/libspirv_to_dxil.a
%{_libdir}/libspirv_to_dxil.so
%endif

%files vulkan-drivers
%if 0%{?with_nvk}
%license LICENSE.dependencies
%endif
%{_libdir}/libvulkan_lvp.so
%{_datadir}/vulkan/icd.d/lvp_icd.*.json
%{_datadir}/drirc.d/00-lavapipe-defaults.conf
%{_libdir}/libVkLayer_MESA_device_select.so
%{_datadir}/vulkan/implicit_layer.d/VkLayer_MESA_device_select.json
%if 0%{?with_vulkan_layers_anti_lag}
%{_libdir}/libVkLayer_MESA_anti_lag.so
%{_datadir}/vulkan/implicit_layer.d/VkLayer_MESA_anti_lag.json
%endif
%if 0%{?with_virtio}
%{_libdir}/libvulkan_virtio.so
%{_datadir}/vulkan/icd.d/virtio_icd.*.json
%{_datadir}/drirc.d/00-venus-defaults.conf
%endif
%if 0%{?with_d3d12}
%{_libdir}/libvulkan_dzn.so
%{_datadir}/vulkan/icd.d/dzn_icd.*.json
%{_datadir}/drirc.d/00-dzn-defaults.conf
%endif
%if 0%{?with_vulkan_hw}
%{_libdir}/libvulkan_radeon.so
%{_datadir}/drirc.d/00-radv-defaults.conf
%{_datadir}/vulkan/icd.d/radeon_icd.*.json
%if 0%{?with_nvk}
%{_libdir}/libvulkan_nouveau.so
%{_datadir}/vulkan/icd.d/nouveau_icd.*.json
%{_datadir}/drirc.d/00-nvk-defaults.conf
%endif
%ifarch %{ix86} x86_64
%{_libdir}/libvulkan_intel.so
%{_datadir}/vulkan/icd.d/intel_icd.*.json
%{_datadir}/drirc.d/00-anv-defaults.conf
%{_libdir}/libvulkan_intel_hasvk.so
%{_datadir}/vulkan/icd.d/intel_hasvk_icd.*.json
%{_datadir}/drirc.d/00-hasvk-defaults.conf
%endif
%ifarch aarch64 x86_64 %{ix86}
%if 0%{?with_asahi}
%{_libdir}/libvulkan_asahi.so
%{_datadir}/vulkan/icd.d/asahi_icd.*.json
%{_datadir}/drirc.d/00-hk-defaults.conf
%endif
%{_libdir}/libvulkan_broadcom.so
%{_datadir}/vulkan/icd.d/broadcom_icd.*.json
%{_datadir}/drirc.d/00-v3dv-defaults.conf
%{_libdir}/libvulkan_freedreno.so
%{_datadir}/vulkan/icd.d/freedreno_icd.*.json
%{_datadir}/drirc.d/00-turnip-defaults.conf
%{_libdir}/libvulkan_panfrost.so
%{_datadir}/vulkan/icd.d/panfrost_icd.*.json
%{_datadir}/drirc.d/00-panvk-defaults.conf
%{_libdir}/libvulkan_powervr_mesa.so
%{_datadir}/vulkan/icd.d/powervr_mesa_icd.*.json
%{_datadir}/drirc.d/00-pvr-defaults.conf
%endif
%endif

%changelog
%autochangelog
