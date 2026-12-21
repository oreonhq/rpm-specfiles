# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 244bca208c86f678ad0a72ff1f744ec8ef922ccf3310851f6c992ff44bb5b4ff

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap
%global postfix_shlibdir %{_libdir}/postfix
%global postfix_queuedir %{_localstatedir}/spool/postfix
%global postfix_datadir %{_sharedstatedir}/postfix
%global postfix_confdir %{_sysconfdir}/postfix

Name:           postfix
Version:        3.11.8
Release:        1%{?dist}
Summary:        Postfix mail transport agent
License:        IPL-1.0 OR EPL-2.0
URL:            https://www.postfix.org/
Source0:        http://ftp.porcupine.org/mirrors/postfix-release/official/%{name}-%{version}.tar.gz
Source1:        postfix.service
Source2:        postfix.sysusers

BuildRequires:  oreon-rpm-macros
BuildRequires:  make
BuildRequires:  m4
BuildRequires:  perl-interpreter
BuildRequires:  pkgconfig
BuildRequires:  systemd-rpm-macros
BuildRequires:  cyrus-sasl-devel
BuildRequires:  libicu-devel
BuildRequires:  lmdb-devel
BuildRequires:  openssl-devel
BuildRequires:  pcre2-devel
BuildRequires:  openldap-devel
BuildRequires:  sqlite-devel
BuildRequires:  libpq-devel
BuildRequires:  mariadb-connector-c-devel

Requires:       setup
Requires:       /sbin/nologin
Requires:       systemd
Provides:       user(postfix)
Provides:       group(postfix)
Provides:       group(postdrop)
%{?sysusers_requires_compat}

%description
Postfix is a fast, easy to administer and secure mail transport agent that
is compatible with sendmail. It supports TLS, SASL authentication and
lmdb lookup tables.

%package ldap
Summary:        LDAP map support for postfix
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description ldap
This package provides LDAP lookup tables for postfix.

%package mysql
Summary:        MySQL map support for postfix
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description mysql
This package provides MySQL lookup tables for postfix.

%package pcre
Summary:        PCRE map support for postfix
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description pcre
This package provides PCRE lookup tables for postfix.

%package pgsql
Summary:        PostgreSQL map support for postfix
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description pgsql
This package provides PostgreSQL lookup tables for postfix.

%package sqlite
Summary:        SQLite map support for postfix
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description sqlite
This package provides SQLite lookup tables for postfix.

%package perl-scripts
Summary:        Postfix utilities written in perl
Requires:       perl-interpreter

%description perl-scripts
This package provides the qshape utility, which prints the postfix queue
distribution by domain and age.

%prep
%oreon_sha256

%autosetup -p1

sed -i -e "s:/usr/local/:/usr/:g" conf/master.cf

%build
%set_build_flags

ccargs="-std=gnu17"
auxlibs="$LDFLAGS"

ccargs="$ccargs -DNO_NIS -DNO_DB -DDEF_DB_TYPE=\\\"lmdb\\\" -DDEF_CACHE_DB_TYPE=\\\"lmdb\\\""
ccargs="$ccargs -DHAS_LMDB $(pkg-config --cflags lmdb)"
ccargs="$ccargs -DHAS_PCRE=2 $(pkg-config --cflags libpcre2-8)"
ccargs="$ccargs -DUSE_TLS"
auxlibs="$auxlibs -lssl -lcrypto"
ccargs="$ccargs -DUSE_SASL_AUTH -DUSE_CYRUS_SASL -I%{_includedir}/sasl"
auxlibs="$auxlibs -lsasl2"
ccargs="$ccargs -DHAS_PGSQL $(pkg-config --cflags libpq)"
ccargs="$ccargs -DHAS_MYSQL $(mysql_config --include)"
ccargs="$ccargs -DHAS_LDAP -DUSE_LDAP_SASL"
ccargs="$ccargs -DHAS_SQLITE $(pkg-config --cflags sqlite3)"

make DEBUG="" \
    OPT="$CFLAGS" \
    CCARGS="$ccargs" \
    AUXLIBS="$auxlibs" \
    AUXLIBS_LDAP="-lldap -llber" \
    AUXLIBS_LMDB="$(pkg-config --libs lmdb)" \
    AUXLIBS_MYSQL="$(mysql_config --libs)" \
    AUXLIBS_PCRE="$(pkg-config --libs libpcre2-8)" \
    AUXLIBS_PGSQL="$(pkg-config --libs libpq)" \
    AUXLIBS_SQLITE="$(pkg-config --libs sqlite3)" \
    config_directory=%{postfix_confdir} \
    meta_directory=%{postfix_confdir} \
    daemon_directory=%{_libexecdir}/postfix \
    shlib_directory=%{postfix_shlibdir} \
    dynamicmaps=yes \
    shared=yes \
    makefiles

make OPT="$CFLAGS"

%install
LD_LIBRARY_PATH=$PWD/lib make non-interactive-package \
    install_root=%{buildroot} \
    command_directory=%{_sbindir} \
    sendmail_path=%{_sbindir}/sendmail \
    mailq_path=%{_bindir}/mailq \
    newaliases_path=%{_bindir}/newaliases \
    readme_directory=%{_pkgdocdir}/readme \
    manpage_directory=%{_mandir} \
    POSTFIX_INSTALL_OPTS=-keep-build-mtime

install -Dpm755 auxiliary/qshape/qshape.pl %{buildroot}%{_sbindir}/qshape
install -Dpm644 man/man1/qshape.1 %{buildroot}%{_mandir}/man1/qshape.1
install -Dpm644 %{SOURCE1} %{buildroot}%{_unitdir}/postfix.service
install -Dpm644 %{SOURCE2} %{buildroot}%{_sysusersdir}/postfix.conf

install -dm755 %{buildroot}%{_pkgdocdir}/defaults
mv %{buildroot}%{postfix_confdir}/*.default %{buildroot}%{_pkgdocdir}/defaults/
rm -f %{buildroot}%{postfix_confdir}/LICENSE %{buildroot}%{postfix_confdir}/TLS_LICENSE
rm -f %{buildroot}%{postfix_confdir}/makedefs.out

pushd %{buildroot}%{postfix_confdir}
for map in ldap mysql pcre pgsql sqlite lmdb; do
    sed -n "/^[[:space:]]*$map/p" dynamicmaps.cf > dynamicmaps.cf.d/$map
    sed -i -e "/^[[:space:]]*$map/d" dynamicmaps.cf
done
sed -i \
    -e '/shlib_directory\/postfix-/d' \
    -e '/meta_directory\/makedefs.out/d' \
    -e '/manpage_directory/d' \
    -e '/config_directory\/LICENSE/d' \
    -e '/config_directory\/TLS_LICENSE/d' \
    -e '/config_directory\/[^/]\+\.cf\.default/d' \
    postfix-files
popd

%oreon_autosplit \
    skip:%{_sbindir}/postdrop \
    skip:%{_sbindir}/postqueue \
    skip:%{_sbindir}/postlog \
    ldap:%{postfix_shlibdir}/postfix-ldap.so \
    ldap:%{postfix_confdir}/dynamicmaps.cf.d/ldap \
    mysql:%{postfix_shlibdir}/postfix-mysql.so \
    mysql:%{postfix_confdir}/dynamicmaps.cf.d/mysql \
    pcre:%{postfix_shlibdir}/postfix-pcre.so \
    pcre:%{postfix_confdir}/dynamicmaps.cf.d/pcre \
    pgsql:%{postfix_shlibdir}/postfix-pgsql.so \
    pgsql:%{postfix_confdir}/dynamicmaps.cf.d/pgsql \
    sqlite:%{postfix_shlibdir}/postfix-sqlite.so \
    sqlite:%{postfix_confdir}/dynamicmaps.cf.d/sqlite \
    perl-scripts:%{_sbindir}/qshape \
    perl-scripts:%{_mandir}/man1/qshape.1

%pre
%sysusers_create_compat %{SOURCE2}

%post
%systemd_post postfix.service

%preun
%systemd_preun postfix.service

%postun
%systemd_postun_with_restart postfix.service

%oreon_files
%license LICENSE TLS_LICENSE
%doc AAAREADME COMPATIBILITY HISTORY PORTING RELEASE_NOTES TLS_ACKNOWLEDGEMENTS
%attr(2755,root,postdrop) %{_sbindir}/postdrop
%attr(2755,root,postdrop) %{_sbindir}/postqueue
%attr(2755,root,postdrop) %{_sbindir}/postlog
%dir %{postfix_confdir}
%dir %{postfix_confdir}/dynamicmaps.cf.d
%dir %{postfix_confdir}/postfix-files.d
%dir %{_libexecdir}/postfix
%dir %{postfix_shlibdir}
%dir %attr(0700,postfix,root) %{postfix_datadir}
%dir %{postfix_queuedir}
%dir %attr(0700,postfix,root) %{postfix_queuedir}/active
%dir %attr(0700,postfix,root) %{postfix_queuedir}/bounce
%dir %attr(0700,postfix,root) %{postfix_queuedir}/corrupt
%dir %attr(0700,postfix,root) %{postfix_queuedir}/defer
%dir %attr(0700,postfix,root) %{postfix_queuedir}/deferred
%dir %attr(0700,postfix,root) %{postfix_queuedir}/flush
%dir %attr(0700,postfix,root) %{postfix_queuedir}/hold
%dir %attr(0700,postfix,root) %{postfix_queuedir}/incoming
%dir %attr(0700,postfix,root) %{postfix_queuedir}/private
%dir %attr(0730,postfix,postdrop) %{postfix_queuedir}/maildrop
%dir %attr(0710,postfix,postdrop) %{postfix_queuedir}/public
%dir %attr(0755,root,root) %{postfix_queuedir}/pid
%dir %attr(0700,postfix,root) %{postfix_queuedir}/saved
%dir %attr(0700,postfix,root) %{postfix_queuedir}/trace

%oreon_files ldap
%oreon_files mysql
%oreon_files pcre
%oreon_files pgsql
%oreon_files sqlite
%oreon_files perl-scripts

%changelog
%autochangelog
