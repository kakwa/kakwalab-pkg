%define pkgname @NAME@
%define _unitdir /usr/lib/systemd/system/

%global debug_package %{nil}

Name:      %{pkgname}
Version:   @VERSION@
Release:   @RELEASE@%{?dist}
Source:    %{pkgname}-%{version}.tar.gz
Source1:   strangsible-server.service
Source2:   server.yml
Source3:   project.yml

URL:       @URL@
Vendor:    @MAINTAINER@
License:   @LICENSE@
Group:     System/Servers
Summary:   @SUMMARY@
BuildRoot: %{_tmppath}/%{pkgname}-%{_build_arch}-%{version}-%{release}-build

BuildRequires: make
BuildRequires: golang >= 1.27
BuildRequires: python3-devel
BuildRequires: pkgconf-pkg-config
BuildRequires: nodejs
BuildRequires: nodejs-npm
BuildRequires: systemd-rpm-macros
BuildRequires: ansible-core
Requires:      ansible-core
Requires:      python3
Requires:      systemd
Requires:      shadow-utils

%description
@DESCRIPTION@

This package provides the strangsible server, a systemd service running
as the strangsible user, configuration in /etc/strangsible and a checkout
directory in /var/lib/strangsible.

%prep
%setup -q -n %{pkgname}-%{version}

%build
export GOPROXY=https://proxy.golang.org
export GOSUMDB=sum.golang.org
export GO111MODULE=on
export GOTOOLCHAIN=auto
export LANG=C.UTF-8
export LC_ALL=C.UTF-8
export HOME=%{_builddir}
export npm_config_cache=%{_builddir}/.npm-cache

# Upstream Makefile: swag (API docs) + ui (npm build, embedded in the
# binary) + go build -o bin/strangsible-server ./cmd/strangsible-server.
# It also exports PKG_CONFIG=scripts/pkg-config-cpy for go.nhat.io/cpy/v3.
make

%check
export GOPROXY=https://proxy.golang.org
export GOSUMDB=sum.golang.org
export GO111MODULE=on
export GOTOOLCHAIN=auto
export LANG=C.UTF-8
export LC_ALL=C.UTF-8
export HOME=%{_builddir}
export ANSIBLE_REMOTE_TMP=/tmp/.ansible/tmp

# Integration suites skip without STRANGSIBLE_TEST_DSN/VAULT env vars.
# Exclude suites whose assumptions do not hold on this distro:
#  - tests/integration/ansible_playbook_wrapper needs ansible-core >= 2.19
#    (VaultSecretsContext); EL10 packages 2.16.
#  - controller/sandbox expects /etc/ssl/certs to be a real directory; on EL
#    it is a symlink to /etc/pki/tls/certs and Build() keys rules by the
#    resolved path (upstream CI only covers Ubuntu).
EXCLUDE=''
if ! python3 -c 'from ansible.parsing.vault import VaultSecretsContext' 2>/dev/null; then
    EXCLUDE='/tests/integration/ansible_playbook_wrapper$'
fi
if [ -L /etc/ssl/certs ]; then
    EXCLUDE="${EXCLUDE:+${EXCLUDE}|}/controller/sandbox$"
fi
PKGS=$(go list ./...)
if [ -n "$EXCLUDE" ]; then
    PKGS=$(printf '%s\n' "$PKGS" | grep -Ev "$EXCLUDE")
fi
go test $PKGS

%install
rm -rf %{buildroot}
install -d %{buildroot}%{_bindir}
install -d %{buildroot}%{_unitdir}
install -d %{buildroot}%{_sysconfdir}/strangsible
install -d %{buildroot}%{_sharedstatedir}/strangsible
install -d %{buildroot}%{_datadir}/doc/%{pkgname}/examples/demo

install -m 755 bin/strangsible-server %{buildroot}%{_bindir}/strangsible-server
install -pm 644 %{SOURCE1} %{buildroot}%{_unitdir}/strangsible-server.service
install -pm 644 %{SOURCE2} %{buildroot}%{_sysconfdir}/strangsible/server.yml
install -pm 644 %{SOURCE3} %{buildroot}%{_sysconfdir}/strangsible/project.yml
install -pm 644 config/project.demo.yml \
    %{buildroot}%{_datadir}/doc/%{pkgname}/examples/project.demo.yml.example
install -pm 644 config/server.sqlite.yml \
    %{buildroot}%{_datadir}/doc/%{pkgname}/examples/server.sqlite.yml.example
install -pm 644 tests/demo/.strangsible.yml tests/demo/playbook.yml \
    tests/demo/inventory.ini \
    %{buildroot}%{_datadir}/doc/%{pkgname}/examples/demo/

%pre
if ! getent passwd strangsible > /dev/null; then
    useradd --system --user-group --home-dir /var/lib/strangsible \
        --no-create-home --shell /sbin/nologin strangsible
fi

%post
install -d -o strangsible -g strangsible -m 0750 /var/lib/strangsible
%systemd_post strangsible-server.service

%preun
%systemd_preun strangsible-server.service

%postun
%systemd_postun_with_restart strangsible-server.service

%clean
rm -rf %{buildroot}

%files
%license LICENSE
%{_bindir}/strangsible-server
%{_unitdir}/strangsible-server.service
%config(noreplace) %{_sysconfdir}/strangsible/server.yml
%config(noreplace) %{_sysconfdir}/strangsible/project.yml
%dir /var/lib/strangsible
%{_datadir}/doc/%{pkgname}/examples/

%changelog
* Mon Dec 14 2026 @MAINTAINER@ <@MAINTAINER_EMAIL@> @VERSION@-@RELEASE@
- Package @NAME@ @VERSION@ (built from source).
