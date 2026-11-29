%global debug_package %{nil}
%global user exim
%global group prometheus

Name: exim_exporter
Version: 1.6.2
Release: 2%{?dist}
Summary: Prometheus exporter for Exim mail server metrics
License: MIT
URL:     https://github.com/gvengel/exim_exporter

Source0: https://github.com/gvengel/exim_exporter/releases/download/v%{version}/%{name}_%{version}_linux_amd64.tar.gz
Source1: %{name}.unit
Source2: %{name}.default

%{?systemd_requires}
Requires(pre): shadow-utils

%description
Prometheus exporter for the Exim 4 mail server.

%prep
%setup -q -D -c %{name}_%{version}_linux_amd64

%build
/bin/true

%install
mkdir -vp %{buildroot}%{_sharedstatedir}/%{name}
install -D -m 755 %{name} %{buildroot}%{_bindir}/%{name}
install -D -m 644 %{SOURCE2} %{buildroot}%{_sysconfdir}/default/%{name}
install -D -m 644 %{SOURCE1} %{buildroot}%{_unitdir}/%{name}.service

%pre
getent group prometheus >/dev/null || groupadd -r prometheus
getent passwd exim >/dev/null || \
useradd -r -g prometheus -d %{_sharedstatedir}/%{name} -s /sbin/nologin -c "exim_exporter service" exim
exit 0

%post
%systemd_post %{name}.service

%preun
%systemd_preun %{name}.service

%postun
%systemd_postun %{name}.service

%files
%defattr(-,root,root,-)
%{_bindir}/%{name}
%config(noreplace) %{_sysconfdir}/default/%{name}
%dir %attr(755, %{user}, %{group}) %{_sharedstatedir}/%{name}
%{_unitdir}/%{name}.service

%changelog
* Sat Nov 28 2026 Ivan Garcia <igarcia@cloudox.org> - 1.6.2-2
- Publish RPMs as GitHub release assets instead of copying them over SSH
- Fix spec typos and normalize summary/changelog
* Mon Apr 06 2026 Ivan Garcia <igarcia@cloudox.org> - 1.6.2-1
- Initial packaging for the 1.6.2 branch
