# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 3c078d7b88faee3d0f68adcee1392b1bed84731b91a337ec894cc88aa8a8b813
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: gnome-shell-extensions
Version: 51.0
Release: 1%{?dist}
Summary: Modify and extend GNOME Shell functionality and behavior
License: GPL-2.0-or-later
URL: https://wiki.gnome.org/Projects/GnomeShell/Extensions
Source0: https://download.gnome.org/sources/gnome-shell-extensions/51/gnome-shell-extensions-%{version}.tar.xz
BuildArch: noarch

Requires: gnome-shell >= 51

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: gettext >= 0.19.6
BuildRequires: glib2
BuildRequires: pkgconfig(systemd)
%endif

%description
GNOME Shell Extensions is a collection of extensions providing additional and
optional functionality to GNOME Shell.

Enabled extensions:
  * apps-menu
  * auto-move-windows
  * drive-menu
  * launch-new-instance
  * light-style
  * native-window-placement
  * places-menu
  * screenshot-window-sizer
  * status-icons
  * system-monitor
  * user-theme
  * window-list
  * windowsNavigator
  * workspace-indicator

%package -n gnome-shell-extension-common
Summary:        Files common to GNOME Shell Extensions
License:        GPL-2.0-or-later
Requires:       gnome-shell >= 51

%description -n gnome-shell-extension-common
GNOME Shell Extensions is a collection of extensions providing additional and
optional functionality to GNOME Shell.

This package provides common data files shared by various extensions.

%package -n gnome-classic-session
Summary:        GNOME "classic" mode session
License:        GPL-2.0-or-later
Requires:       gnome-shell-extension-apps-menu = %{version}-%{release}
Requires:       gnome-shell-extension-launch-new-instance = %{version}-%{release}
Requires:       gnome-shell-extension-places-menu = %{version}-%{release}
Requires:       gnome-shell-extension-window-list = %{version}-%{release}
Requires:       nautilus
%if ! %{with x11}
%endif

%description -n gnome-classic-session
This package contains the required components for the GNOME Shell "classic"
mode, which aims to provide a GNOME 2-like user interface.

%if %{with x11}
%package -n gnome-classic-session-xsession
Summary:        GNOME "classic" mode session on X11
License:        GPL-2.0-or-later
Requires:       gnome-classic-session = %{version}-%{release}
# The X11 session is deprecated and eventually will be removed

%description -n gnome-classic-session-xsession
This package contains the required components for the GNOME Shell "classic"
mode on X11, which aims to provide a GNOME 2-like user interface.
%endif

%package -n gnome-shell-extension-apps-menu
Summary:        Application menu for GNOME Shell
License:        GPL-2.0-or-later
Requires:       gnome-shell-extension-common = %{version}-%{release}
Requires:       gnome-menus

%description  -n gnome-shell-extension-apps-menu
This GNOME Shell extension adds a GNOME 2.x style menu for applications.

%package -n gnome-shell-extension-auto-move-windows
Summary:        Assign specific workspaces to applications in GNOME Shell
License:        GPL-2.0-or-later
Requires:       gnome-shell-extension-common = %{version}-%{release}

%description -n gnome-shell-extension-auto-move-windows
This GNOME Shell extension enables easy workspace management. A specific
workspace can be assigned to each application as soon as it creates a window, in
a manner configurable with a GSettings key.

%package -n gnome-shell-extension-drive-menu
Summary:        Drive status menu for GNOME Shell
License:        GPL-2.0-or-later
Requires:       gnome-shell-extension-common = %{version}-%{release}

%description -n gnome-shell-extension-drive-menu
This GNOME Shell extension provides a panel status menu for accessing and
unmounting removable devices.

%package -n gnome-shell-extension-launch-new-instance
Summary:        Always launch a new application instance for GNOME Shell
License:        GPL-2.0-or-later
Requires:       gnome-shell-extension-common = %{version}-%{release}

%description  -n gnome-shell-extension-launch-new-instance
This GNOME Shell extension modifies the behavior of clicking in the dash and app
launcher to always launch a new application instance.

%package -n gnome-shell-extension-light-style
Summary:        Use light style in GNOME Shell
License:        GPL-2.0-or-later
Requires:       gnome-shell-extension-common = %{version}-%{release}

%description  -n gnome-shell-extension-light-style
This GNOME Shell extension changes the default style to light.

%package -n gnome-shell-extension-native-window-placement
Summary:        Native window placement for GNOME Shell
License:        GPL-2.0-or-later
Requires:       gnome-shell-extension-common = %{version}-%{release}

%description  -n gnome-shell-extension-native-window-placement
This GNOME Shell extension provides additional configurability for the window
layout in the overview, including a mechanism similar to KDE4.

%package -n gnome-shell-extension-places-menu
Summary:        Places status menu for GNOME Shell
License:        GPL-2.0-or-later
Requires:       gnome-shell-extension-common = %{version}-%{release}

%description -n gnome-shell-extension-places-menu
This GNOME Shell extension add a system status menu for quickly navigating
places in the system.

%package -n gnome-shell-extension-screenshot-window-sizer
Summary:        Screenshot window sizer for GNOME Shell
License:        GPL-2.0-or-later
Requires:       gnome-shell-extension-common = %{version}-%{release}

%description -n gnome-shell-extension-screenshot-window-sizer
This GNOME Shell extension allows to easily resize windows for GNOME Software
screenshots.

%package -n gnome-shell-extension-status-icons
Summary:        Status icons support for GNOME Shell
License:        GPL-2.0-or-later
Requires:       gnome-shell-extension-common = %{version}-%{release}

%description -n gnome-shell-extension-status-icons
This GNOME Shell extension displays status icons in the top bar.

%package -n gnome-shell-extension-system-monitor
Summary:        System monitor for GNOME Shell
License:        GPL-2.0-or-later
Requires:       gnome-shell-extension-common = %{version}-%{release}

%description -n gnome-shell-extension-system-monitor
This GNOME Shell extension displays system usage information in the top bar.

%package -n gnome-shell-extension-user-theme
Summary:        Support for custom themes in GNOME Shell
License:        GPL-2.0-or-later
Requires:       gnome-shell-extension-common = %{version}-%{release}

%description -n gnome-shell-extension-user-theme
This GNOME Shell extension enables loading a GNOME Shell theme from
~/.themes/<name>/gnome-shell/.

%package -n gnome-shell-extension-window-list
Summary:        Display a window list at the bottom of the screen in GNOME Shell
License:        GPL-2.0-or-later
Requires:       gnome-shell-extension-common = %{version}-%{release}

%description -n gnome-shell-extension-window-list
This GNOME Shell extension displays a window list at the bottom of the screen.

%package -n gnome-shell-extension-windowsNavigator
Summary:        Support for keyboard selection of windows and workspaces in GNOME Shell
License:        GPL-2.0-or-later
Requires:       gnome-shell-extension-common = %{version}-%{release}

%description -n gnome-shell-extension-windowsNavigator
This GNOME Shell extension enables keyboard selection of windows and workspaces
in overlay mode, by pressing the Alt and Ctrl key respectively.

%package -n gnome-shell-extension-workspace-indicator
Summary:        Workspace indicator for GNOME Shell
License:        GPL-2.0-or-later
Requires:       gnome-shell-extension-common = %{version}-%{release}

%description -n gnome-shell-extension-workspace-indicator
This GNOME Shell extension add a system status menu for quickly changing
workspaces.

%prep
%oreon_sha256
%autosetup -p1

%build
%oreon_meson -Dextension_set=all -Dclassic_mode=true
%oreon_meson_build

%install
%oreon_meson_install
%find_lang gnome-shell-extensions

%files -n gnome-shell-extension-common -f gnome-shell-extensions.lang
%doc NEWS README.md
%license COPYING

%files -n gnome-classic-session
%{_datadir}/gnome-shell/modes/classic.json
%{_datadir}/wayland-sessions/gnome-classic.desktop
%{_datadir}/gnome-session/sessions/gnome-classic.session
%{_datadir}/glib-2.0/schemas/00_org.gnome.shell.extensions.classic.gschema.override
%{_userunitdir}/gnome-session@gnome-classic.target.d*

%if %{with x11}
%files -n gnome-classic-session-xsession
%{_datadir}/xsessions/gnome-classic.desktop
%{_datadir}/xsessions/gnome-classic-xorg.desktop
%endif

%files -n gnome-shell-extension-apps-menu
%{_datadir}/glib-2.0/schemas/org.gnome.shell.extensions.apps-menu.gschema.xml
%{_datadir}/gnome-shell/extensions/apps-menu*/

%files -n gnome-shell-extension-auto-move-windows
%{_datadir}/glib-2.0/schemas/org.gnome.shell.extensions.auto-move-windows.gschema.xml
%{_datadir}/gnome-shell/extensions/auto-move-windows*/

%files -n gnome-shell-extension-drive-menu
%{_datadir}/gnome-shell/extensions/drive-menu*/

%files -n gnome-shell-extension-launch-new-instance
%{_datadir}/gnome-shell/extensions/launch-new-instance*/

%files -n gnome-shell-extension-light-style
%{_datadir}/gnome-shell/extensions/light-style*/

%files -n gnome-shell-extension-native-window-placement
%{_datadir}/glib-2.0/schemas/org.gnome.shell.extensions.native-window-placement.gschema.xml
%{_datadir}/gnome-shell/extensions/native-window-placement*/

%files -n gnome-shell-extension-places-menu
%{_datadir}/gnome-shell/extensions/places-menu*/

%files -n gnome-shell-extension-screenshot-window-sizer
%{_datadir}/glib-2.0/schemas/org.gnome.shell.extensions.screenshot-window-sizer.gschema.xml
%{_datadir}/gnome-shell/extensions/screenshot-window-sizer*/

%files -n gnome-shell-extension-status-icons
%{_datadir}/gnome-shell/extensions/status-icons*/

%files -n gnome-shell-extension-system-monitor
%{_datadir}/glib-2.0/schemas/org.gnome.shell.extensions.system-monitor.gschema.xml
%{_datadir}/gnome-shell/extensions/system-monitor*/

%files -n gnome-shell-extension-user-theme
%{_datadir}/glib-2.0/schemas/org.gnome.shell.extensions.user-theme.gschema.xml
%{_datadir}/gnome-shell/extensions/user-theme*/

%files -n gnome-shell-extension-window-list
%{_datadir}/gnome-shell/extensions/window-list*/
%{_datadir}/glib-2.0/schemas/org.gnome.shell.extensions.window-list.gschema.xml

%files -n gnome-shell-extension-windowsNavigator
%{_datadir}/gnome-shell/extensions/windowsNavigator*/

%files -n gnome-shell-extension-workspace-indicator
%{_datadir}/gnome-shell/extensions/workspace-indicator*/
%{_datadir}/glib-2.0/schemas/org.gnome.shell.extensions.workspace-indicator.gschema.xml
