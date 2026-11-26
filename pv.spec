#
# Conditional build:
%bcond_without	tests		# build without tests

Summary:	Pipe Viewer - tool for monitoring the progress of data through a pipeline
Summary(pl.UTF-8):	Pipe Viewer - monitorowanie przepływu danych przez potok
Name:		pv
Version:	1.12.7
Release:	1
License:	GPL v3+
Group:		Applications
Source0:	https://www.ivarch.com/programs/sources/%{name}-%{version}.tar.gz
# Source0-md5:	29d44cfe4455f3d90bd601806d3a6189
URL:		http://www.ivarch.com/programs/pv.shtml
BuildRequires:	gettext-tools >= 0.21
# the unit tests call usleep(1)
BuildRequires:	rc-scripts
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
Pipe Viewer is a terminal-based tool for monitoring the progress of
data through a pipeline. It can be inserted into any normal pipeline
between two processes to give a visual indication of how quickly data
is passing through, how long it has taken, how near to completion it
is, and an estimate of how long it will be until completion.

%description -l pl.UTF-8
Pipe Viewer jest tekstowym narzędziem do monitorowania przepływu
danych przez potok. Może być wstawiony w dowolny potok pomiędzy dwa
procesy w celu wizualizacji prędkości z jaką dane przepływają pomiędzy
nimi, ile czasu im to zajmuje, ile jeszcze zostało do ukończenia i ile
mniej więcej czasu to będzie trwało.

%prep
%setup -q

%build
%configure
%{__make}
%if %{with tests}
# valgrind refuses to run without glibc debuginfo, and is not a BuildRequires
%{__make} test SKIP_VALGRIND_TESTS=1
%endif

%install
rm -rf $RPM_BUILD_ROOT
%{__make} install \
	DESTDIR=$RPM_BUILD_ROOT

# docs are packaged with %doc
rm -r $RPM_BUILD_ROOT%{_docdir}/%{name}

%find_lang %{name}

%clean
rm -rf $RPM_BUILD_ROOT

%files -f %{name}.lang
%defattr(644,root,root,755)
%doc README.md docs/{ACKNOWLEDGEMENTS,DEVELOPERS,NEWS}.md
%attr(755,root,root) %{_bindir}/pv
%{_mandir}/man1/pv.1*
%lang(uk) %{_localedir}/uk/LC_MESSAGES/pv.mo
