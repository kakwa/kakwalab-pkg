%define pkgname @NAME@

Name:      %{pkgname}
Version:   @VERSION@
Release:   @RELEASE@%{?dist}
Source:    %{pkgname}-%{version}.tar.gz

URL:       @URL@
Vendor:    @MAINTAINER@
License:   @LICENSE@
Group:     System Environment/Libraries
Summary:   @SUMMARY@
BuildRoot: %{_tmppath}/%{pkgname}-%{_build_arch}-%{version}-%{release}-build

BuildRequires: cmake
BuildRequires: gcc
BuildRequires: gcc-c++
BuildRequires: pcre2-devel
BuildRequires: jansson-devel
Requires:      pcre2
Requires:      jansson

%description
@DESCRIPTION@

This package provides the libldfl shared library and the ldfl-cli wrapper
for running commands with LDFL rules via LD_PRELOAD.

%prep
%setup -q -n %{pkgname}-%{version}

%build
# CUnit is optional (tests only); unset it so CMake does not fail
# configuration with CUNIT_LIBRARY-NOTFOUND when cunit-devel is absent.
%cmake -DCMAKE_SKIP_RPATH=TRUE -DLIB_INSTALL_DIR=%{_lib} -DBUILD_TESTS=OFF -DCUNIT_LIBRARY=
%cmake_build

%install
%cmake_install

%post -p /sbin/ldconfig
%postun -p /sbin/ldconfig

%files
%license LICENSE
%doc README.md examples/
%{_bindir}/ldfl-cli
%{_libdir}/libldfl.so*

%changelog
* Wed Dec 23 2026 @MAINTAINER@ <@MAINTAINER_EMAIL@> 0.1.0-1
- Package ldfl 0.1.0.
