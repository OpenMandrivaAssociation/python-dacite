Name:		python-dacite
Version:	1.9.2
Release:	1
Summary:	Simple creation of data classes from dictionaries.
License:	MIT
Group:		Development/Python
URL:		https://github.com/konradhalas/dacite
Source0:	dacite-1.9.2.tar.gz
BuildArch:	noarch
BuildSystem:	python
BuildRequires:	python
BuildRequires:	pkgconfig(python)
BuildRequires:	python%{pyver}dist(pip)
BuildRequires:	python%{pyver}dist(setuptools)
BuildRequires:	python%{pyver}dist(wheel)


%description
Simple creation of data classes from dictionaries.

%prep
%setup -q -n dacite-1.9.2

%files
%license LICENSE
%doc README.md
%{python_sitelib}/dacite
%{python_sitelib}/dacite-1.9.2.dist-info
