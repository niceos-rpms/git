%global libname libargon2

Name:           git
Version:        2.52.0
Release:        1%{?dist}
Summary:        Distributed version control system
Summary(ru):    Распределённая система контроля версий
License:        GPL-2.0-only
URL:            http://git-scm.com

Source0:        https://www.kernel.org/pub/software/scm/git/%{name}-%{version}.tar.xz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  curl-devel
BuildRequires:  openssl-devel
BuildRequires:  python3-devel

Requires:       curl
Requires:       expat
Requires:       openssl

%description
Git is a distributed version control system designed for efficient management
of changes in projects. It tracks history, supports fast branching and merging,
and helps teams collaborate on code and other content.

%description -l ru
Git — распределённая система контроля версий, предназначенная для эффективного
управления изменениями в проектах. Она позволяет отслеживать историю, создавать
ветки для параллельной разработки и облегчает совместную работу над кодом.

%prep
%autosetup -p1

%build
%configure \
  --libexec=%{_libexecdir} \
  --with-gitconfig=%{_sysconfdir}/gitconfig \
  --with-python=python3 \
  --with-libpcre2

%make_build CFLAGS="%{optflags}" CXXFLAGS="%{optflags}"

%install
%make_install %{?_smp_mflags}
install -vdm 755 %{buildroot}%{_datadir}/bash-completion/completions
install -m 0644 contrib/completion/git-completion.bash \
  %{buildroot}%{_datadir}/bash-completion/completions/git
%{_fixperms} %{buildroot}/*

%check
# RU: Тесты запускаются от отдельного пользователя через sudo (сохранено без изменения семантики).
# EN: Tests are run as a separate user via sudo (semantics preserved).
chmod g+w . -R
useradd test -G root -m
sudo -u test make %{?_smp_mflags} test

%post
if [ $1 -eq 1 ]; then
  git config --system http.sslCAPath %{_sysconfdir}/ssl/certs
fi

%files
%defattr(-,root,root)
%{_bindir}/*
%{_datadir}/git-core/templates
%{_datadir}/bash-completion/
%{_libexecdir}/git-core/*
%exclude %{_bindir}/git-cvsserver
%exclude %{_datadir}/git-core/templates/hooks/*.sample
%{_datadir}/locale/*/LC_MESSAGES/*
%{_datadir}/perl5/*
%{_datadir}/git-gui/*
%{_datadir}/gitk/*
%{_datadir}/gitweb/*
%{_datadir}/git-core/templates/hooks/*.sample

%changelog
* Thu Jan 08 2026 NiceOS Team <niceos@ncsgp.ru> - 2.52.0-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
