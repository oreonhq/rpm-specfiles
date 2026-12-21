%global source0_hash none

Name:           python-markdown-it-py
Version:        4.2.0
Release:        %autorelease
# Fill in the actual package summary to submit package to Fedora
Summary:        Python port of markdown-it. Markdown parsing, done right!

# Check if the automatically generated License and its spelling is correct for Fedora
# https://docs.fedoraproject.org/en-US/packaging-guidelines/LicensingGuidelines/
License:        MIT
URL:            https://github.com/executablebooks/markdown-it-py
Source:         %{pypi_source markdown_it_py}
Patch0:         markdown-it-py-flit-core-4.patch

BuildArch:      noarch

%bcond_with check
BuildRequires:  python3-devel
BuildRequires:  python3-packaging
BuildRequires:  pyproject-rpm-macros
BuildRequires:  python3-flit-core


# Fill in the actual package description to submit package to Fedora
%global _description %{expand:
This is package 'markdown-it-py' generated automatically by pyp2spec.}

%description %_description

%package -n     python3-markdown-it-py
Summary:        %{summary}
Requires:       python3-mdurl
Provides:       python3dist(markdown-it-py) = %{version}

%description -n python3-markdown-it-py %_description

# For official Fedora packages, review which extras should be actually packaged
# See: https://docs.fedoraproject.org/en-US/packaging-guidelines/Python/#Extras

%prep
%autosetup -p1 -n markdown_it_py-%{version}




%build
%pyproject_wheel


%install
%pyproject_install
# For official Fedora packages, including files with '*' +auto is not allowed
# Replace it with a list of relevant Python modules/globs and list extra files in %%files
%pyproject_save_files '*' +auto


%check
%if %{with check}
%_pyproject_check_import_allow_no_modules -t
%endif


%files -n python3-markdown-it-py -f %{pyproject_files}
%{_bindir}/markdown-it

%changelog
%autochangelog
