# main package is archful to run tests everywhere but produces noarch packages
%global         debug_package %{nil}

Summary:        A set of tools for analyzing and manipulating ELF files in Python
Summary(ru):    Набор инструментов для анализа и обработки ELF файлов на языке Python
Name:           python3-pyelftools
Version:        0.32
Release:        1%{?dist}
License:        Unlicense AND MIT
URL:            https://github.com/eliben/pyelftools
Source0:        https://github.com/eliben/pyelftools/archive/v%{version}/%{name}-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

%description
pyelftools is a Python library providing tools for parsing and analyzing ELF
(Executable and Linkable Format) files and DWARF debugging information. It is
useful for low-level development tasks such as inspection, debugging, and
reverse engineering.

%description -l ru
pyelftools — библиотека на Python, предоставляющая инструменты для разбора и
анализа ELF-файлов (Executable and Linkable Format) и отладочной информации
DWARF. Полезна для низкоуровневых задач, таких как инспекция, отладка и
реверс-инжиниринг.

%prep
%autosetup -n pyelftools-%{version}

%ifnarch x86_64
# RU: На некоторых архитектурах тесты не используют/не ожидают эти бинарники.
# EN: On some architectures tests do not use/expect these helper binaries.
rm -f test/external_tools/llvm-dwarfdump
rm -f test/external_tools/readelf
%endif

%build
%{py3_build}

%install
%{py3_install}

pushd %{buildroot}%{_bindir}
mv readelf.py pyreadelf-%{python3_version}
ln -s pyreadelf-%{python3_version} pyreadelf-3
ln -s pyreadelf-3 pyreadelf
popd

%check
%{__python3} test/run_all_unittests.py
%{__python3} test/run_examples_test.py
# RU: Тесты могут падать из-за различий форматирования вывода readelf из binutils.
# EN: Tests may fail due to differences in output formatting from binutils' readelf.
%{__python3} test/run_readelf_tests.py || :

%files
%license LICENSE
%doc CHANGES
%{_bindir}/pyreadelf
%{_bindir}/pyreadelf-%{python3_version}
%{_bindir}/pyreadelf-3
%{python3_sitelib}/*

%changelog
* Sat Jan 10 2026 NiceOS Team <niceos@ncsgp.ru> - 0.32-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
