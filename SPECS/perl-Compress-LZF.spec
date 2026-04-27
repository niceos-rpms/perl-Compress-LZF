Name:           perl-Compress-LZF
Version:        3.8
Release:        1%{?dist}
Summary:        Lightweight LZF compression (Perl XS binding)
Summary(ru):    Лёгкое сжатие LZF (Perl XS биндинг)
License:        GPL-1.0-or-later OR Artistic-1.0-Perl
URL:            https://metacpan.org/release/Compress-LZF
Source0:        Compress-LZF-%{version}.tar.gz
Patch0:         https://src.fedoraproject.org/rpms/perl-Compress-LZF/raw/rawhide/f/Compress-LZF-3.8-Unbundle-liblzf.patch

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      %{_arch}

# RU: Примечание по лицензиям исходников:
# RU:  - файлы liblzf: BSD или GPLv2+ (но в бинарный пакет они не попадают, т.к. используем системный liblzf)
# RU:  - perlmulticore.h: Public Domain или CC0 (также используем системный вариант)
# EN: Notes on upstream licensing:
# EN:  - liblzf sources: BSD or GPLv2+ (not shipped here because we use system liblzf)
# EN:  - perlmulticore.h: Public Domain or CC0 (also using system variant)

# RU: Инструменты Perl для сборки XS-модуля.
# EN: Perl toolchain for building an XS module.
BuildRequires:  perl
BuildRequires:  perl-devel
BuildRequires:  perl(ExtUtils::MakeMaker)

# RU: Нативные зависимости (используем системные реализации).
# EN: Native dependencies (use system implementations).
BuildRequires:  liblzf-devel
# BuildRequires:  perlmulticore-static

# RU: Зависимости модуля.
# EN: Module dependencies.
BuildRequires:  perl(DynaLoader)
BuildRequires:  perl(Exporter)

# RU: Тестовый набор.
# EN: Test suite.
BuildRequires:  perl(Storable)
BuildRequires:  perl(Test::Harness)

%description
Compress::LZF is a Perl XS binding to the LZF compression library. It is designed
to be extremely lightweight and fast, and this package uses the system liblzf
instead of bundled sources.

%description -l ru
Compress::LZF — XS-биндинг для библиотеки сжатия LZF. LZF — очень лёгкий
(по коду и по ресурсам) алгоритм Lempel–Ziv-Free, хорошо подходящий для
сценариев, где важны скорость и минимальные накладные расходы.

Модуль предоставляет доступ к LZF-сжатию/распаковке из Perl, используя
системную библиотеку liblzf (без вендоринга).

%prep
%setup -q -n Compress-LZF-%{version}

# RU: Убираем вендоринг liblzf: используем системный liblzf.
# EN: Unbundle liblzf: use the system liblzf.
%patch -P 0 -p1

%build
PERL_MM_USE_DEFAULT=1 \
%{__perl} Makefile.PL \
    INSTALLDIRS=vendor \
    OPTIMIZE="%{optflags}" \
    NO_PACKLIST=1 \
    NO_PERLLOCAL=1

%make_build

%install
%make_install

%perl_process_packlist
%perl_gen_filelist

%{_fixperms} %{buildroot}

%check
%make_build test

%post -p /sbin/ldconfig
%postun -p /sbin/ldconfig

%files -f %{name}.files
%license COPYING COPYING.Artistic COPYING.GNU
%doc Changes README

%changelog
* Fri Jan 16 2026 NiceOS Team <niceos@ncsgp.ru> - 3.8-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
