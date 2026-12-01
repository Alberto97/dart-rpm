%global debug_package %{nil}
%define _build_id_links none
%define __os_install_post %{nil}

Name:           dart
Version:        3.14.2
Release:        1%{?dist}
Summary:        Dart SDK

License:        BSD
URL:            https://dart.dev/

Source0:        https://storage.googleapis.com/dart-archive/channels/stable/release/%{version}/sdk/dartsdk-linux-x64-release.zip
Source1:        https://storage.googleapis.com/dart-archive/channels/stable/release/%{version}/sdk/dartsdk-linux-arm64-release.zip
Source2:        https://storage.googleapis.com/dart-archive/channels/stable/release/%{version}/sdk/dartsdk-linux-arm-release.zip

%description
The Dart SDK has the libraries and command-line tools that you need to develop Dart web, command-line, and server apps.

%prep

%ifarch x86_64
%autosetup -T -b 0 -n dart-sdk
%elifarch aarch64
%autosetup -T -b 1 -n dart-sdk
%elifarch %{arm}
%autosetup -T -b 2 -n dart-sdk
%endif

%install
install -dp %{buildroot}%{_bindir}
install -dp %{buildroot}%{_libdir}/dart
cp -pr . %{buildroot}%{_libdir}/dart
%{__ln_s} -f ../%{_lib}/dart/bin/dart %{buildroot}%{_bindir}/dart


%files
%license LICENSE
%{_bindir}/dart
%{_libdir}/dart/*

%changelog
* Tue Dec 01 2026 Github Actions <github-actions@users.noreply.github.com> - 3.14.2-1
- Update Dart SDK

* Wed Nov 18 2026 Github Actions <github-actions@users.noreply.github.com> - 3.14.1-1
- Update Dart SDK

* Thu Nov 12 2026 Github Actions <github-actions@users.noreply.github.com> - 3.14.0-1
- Update Dart SDK

* Fri Oct 23 2026 Github Actions <github-actions@users.noreply.github.com> - 3.13.7-1
- Update Dart SDK

* Wed Oct 21 2026 Github Actions <github-actions@users.noreply.github.com> - 3.13.6-1
- Update Dart SDK

* Wed Sep 30 2026 Github Actions <github-actions@users.noreply.github.com> - 3.13.5-1
- Update Dart SDK

* Wed Sep 16 2026 Github Actions <github-actions@users.noreply.github.com> - 3.13.4-1
- Update Dart SDK

* Wed Sep 02 2026 Github Actions <github-actions@users.noreply.github.com> - 3.13.3-1
- Update Dart SDK

* Wed Aug 26 2026 Github Actions <github-actions@users.noreply.github.com> - 3.13.2-1
- Update Dart SDK

* Wed Aug 19 2026 Github Actions <github-actions@users.noreply.github.com> - 3.13.1-1
- Update Dart SDK

* Thu Aug 13 2026 Github Actions <github-actions@users.noreply.github.com> - 3.13.0-1
- Update Dart SDK

* Wed Jun 10 2026 Github Actions <github-actions@users.noreply.github.com> - 3.12.2-1
- Update Dart SDK

* Wed May 27 2026 Github Actions <github-actions@users.noreply.github.com> - 3.12.1-1
- Update Dart SDK

* Tue May 19 2026 Github Actions <github-actions@users.noreply.github.com> - 3.12.0-1
- Update Dart SDK

* Thu May 07 2026 Github Actions <github-actions@users.noreply.github.com> - 3.11.6-1
- Update Dart SDK

* Thu Apr 16 2026 Github Actions <github-actions@users.noreply.github.com> - 3.11.5-1
- Update Dart SDK

* Wed Mar 25 2026 Github Actions <github-actions@users.noreply.github.com> - 3.11.4-1
- Update Dart SDK

* Wed Mar 18 2026 Github Actions <github-actions@users.noreply.github.com> - 3.11.3-1
- Update Dart SDK

* Wed Mar 11 2026 Github Actions <github-actions@users.noreply.github.com> - 3.11.2-1
- Update Dart SDK

* Wed Feb 25 2026 Github Actions <github-actions@users.noreply.github.com> - 3.11.1-1
- Update Dart SDK

* Tue Feb 10 2026 Github Actions <github-actions@users.noreply.github.com> - 3.11.0-1
- Update Dart SDK

* Wed Feb 04 2026 Github Actions <github-actions@users.noreply.github.com> - 3.10.9-1
- Update Dart SDK

* Wed Jan 28 2026 Github Actions <github-actions@users.noreply.github.com> - 3.10.8-1
- Update Dart SDK

* Wed Dec 24 2025 Github Actions <github-actions@users.noreply.github.com> - 3.10.7-1
- Update Dart SDK

* Wed Dec 17 2025 Github Actions <github-actions@users.noreply.github.com> - 3.10.6-1
- Update Dart SDK

* Wed Dec 10 2025 Github Actions <github-actions@users.noreply.github.com> - 3.10.4-1
- Update Dart SDK

* Wed Dec 03 2025 Github Actions <github-actions@users.noreply.github.com> - 3.10.3-1
- Update Dart SDK

* Wed Nov 26 2025 Github Actions <github-actions@users.noreply.github.com> - 3.10.2-1
- Update Dart SDK

* Wed Nov 19 2025 Github Actions <github-actions@users.noreply.github.com> - 3.10.1-1
- Update Dart SDK

* Thu Nov 13 2025 Github Actions <github-actions@users.noreply.github.com> - 3.10.0-1
- Update Dart SDK

* Wed Oct 01 2025 Github Actions <github-actions@users.noreply.github.com> - 3.9.4-1
- Update Dart SDK

* Wed Sep 10 2025 Github Actions <github-actions@users.noreply.github.com> - 3.9.3-1
- Update Dart SDK

* Thu Aug 28 2025 Github Actions <github-actions@users.noreply.github.com> - 3.9.2-1
- Update Dart SDK

* Thu Aug 21 2025 Github Actions <github-actions@users.noreply.github.com> - 3.9.1-1
- Update Dart SDK

* Thu Aug 14 2025 Github Actions <github-actions@users.noreply.github.com> - 3.9.0-1
- Update Dart SDK

* Tue Aug 05 2025 Github Actions <github-actions@users.noreply.github.com> - 3.8.3-1
- Update Dart SDK

* Fri Jul 18 2025 Github Actions <github-actions@users.noreply.github.com> - 3.8.2-1
- Update Dart SDK

* Thu May 29 2025 Github Actions <github-actions@users.noreply.github.com> - 3.8.1-1
- Update Dart SDK

* Fri May 23 2025 Github Actions <github-actions@users.noreply.github.com> - 3.8.0-1
- Update Dart SDK

* Thu May 22 2025 Alberto Pedron <albertop2197@gmail.com> - 3.8.0-2
- Disable debug info

* Wed May 21 2025 Github Actions <github-actions@users.noreply.github.com> - 3.8.0-1
- Update Dart SDK

* Fri Apr 18 2025 Github Actions <github-actions@users.noreply.github.com> - 3.7.3-1
- Update Dart SDK

* Thu Mar 13 2025 Github Actions <github-actions@users.noreply.github.com> - 3.7.2-1
- Update Dart SDK

* Thu Feb 27 2025 Github Actions <github-actions@users.noreply.github.com> - 3.7.1-1
- Update Dart SDK

* Thu Feb 13 2025 Github Actions <github-actions@users.noreply.github.com> - 3.7.0-1
- Update Dart SDK

* Fri Jan 31 2025 Github Actions <github-actions@users.noreply.github.com> - 3.6.2-1
- Update Dart SDK

* Thu Jan 09 2025 Github Actions <github-actions@users.noreply.github.com> - 3.6.1-1
- Update Dart SDK

* Thu Dec 12 2024 Github Actions <github-actions@users.noreply.github.com> - 3.6.0-1
- Update Dart SDK

* Fri Oct 18 2024 Github Actions <github-actions@users.noreply.github.com> - 3.5.4-1
- Update Dart SDK

* Fri Sep 13 2024 Github Actions <github-actions@users.noreply.github.com> - 3.5.3-1
- Update Dart SDK

* Thu Aug 29 2024 Github Actions <github-actions@users.noreply.github.com> - 3.5.2-1
- Update Dart SDK

* Sat Aug 17 2024 Github Actions <github-actions@users.noreply.github.com> - 3.5.1-1
- Update Dart SDK

* Wed Aug 07 2024 Github Actions <github-actions@users.noreply.github.com> - 3.5.0-1
- Update Dart SDK

* Thu Jun 13 2024 Github Actions <github-actions@users.noreply.github.com> - 3.4.4-1
- Update Dart SDK

* Thu Jun 06 2024 Github Actions <github-actions@users.noreply.github.com> - 3.4.3-1
- Update Dart SDK

* Thu May 30 2024 Github Actions <github-actions@users.noreply.github.com> - 3.4.2-1
- Update Dart SDK

* Thu May 23 2024 Github Actions <github-actions@users.noreply.github.com> - 3.4.1-1
- Update Dart SDK

* Tue May 14 2024 Github Actions <github-actions@users.noreply.github.com> - 3.4.0-1
- Update Dart SDK

* Thu Apr 18 2024 Github Actions <github-actions@users.noreply.github.com> - 3.3.4-1
- Update Dart SDK

* Thu Mar 28 2024 Github Actions <github-actions@users.noreply.github.com> - 3.3.3-1
- Update Dart SDK

* Thu Mar 21 2024 Github Actions <github-actions@users.noreply.github.com> - 3.3.2-1
- Update Dart SDK

* Thu Mar 07 2024 Github Actions <github-actions@users.noreply.github.com> - 3.3.1-1
- Update Dart SDK

* Fri Feb 16 2024 Github Actions <github-actions@users.noreply.github.com> - 3.3.0-1
- Update Dart SDK

* Thu Jan 25 2024 Github Actions <github-actions@users.noreply.github.com> - 3.2.6-1
- Update Dart SDK

* Thu Jan 18 2024 Github Actions <github-actions@users.noreply.github.com> - 3.2.5-1
- Update Dart SDK

* Fri Dec 22 2023 Github Actions <github-actions@users.noreply.github.com> - 3.2.4-1
- Update Dart SDK

* Thu Dec 07 2023 Github Actions <github-actions@users.noreply.github.com> - 3.2.3-1
- Update Dart SDK

* Thu Nov 30 2023 Github Actions <github-actions@users.noreply.github.com> - 3.2.2-1
- Update Dart SDK

* Thu Nov 23 2023 Github Actions <github-actions@users.noreply.github.com> - 3.2.1-1
- Update Dart SDK

* Thu Nov 16 2023 Github Actions <github-actions@users.noreply.github.com> - 3.2.0-1
- Update Dart SDK

* Thu Oct 26 2023 Github Actions <github-actions@users.noreply.github.com> - 3.1.5-1
- Update Dart SDK

* Thu Oct 19 2023 Github Actions <github-actions@users.noreply.github.com> - 3.1.4-1
- Update Dart SDK

* Thu Sep 28 2023 Github Actions <github-actions@users.noreply.github.com> - 3.1.3-1
- Update Dart SDK

* Thu Sep 14 2023 Github Actions <github-actions@users.noreply.github.com> - 3.1.2-1
- Update Dart SDK

* Fri Sep 08 2023 Github Actions <github-actions@users.noreply.github.com> - 3.1.1-1
- Update Dart SDK

* Thu Aug 17 2023 Github Actions <github-actions@users.noreply.github.com> - 3.1.0-1
- Update Dart SDK

* Thu Jul 27 2023 Github Actions <github-actions@users.noreply.github.com> - 3.0.7-1
- Update Dart SDK

* Thu Jul 13 2023 Github Actions <github-actions@users.noreply.github.com> - 3.0.6-1
- Update Dart SDK

* Thu Jun 15 2023 Github Actions <github-actions@users.noreply.github.com> - 3.0.5-1
- Update Dart SDK

* Fri Jun 09 2023 Github Actions <github-actions@users.noreply.github.com> - 3.0.4-1
- Update Dart SDK

* Fri Jun 02 2023 Github Actions <github-actions@users.noreply.github.com> - 3.0.3-1
- Update Dart SDK

* Thu May 25 2023 Github Actions <github-actions@users.noreply.github.com> - 3.0.2-1
- Update Dart SDK

* Thu May 18 2023 Github Actions <github-actions@users.noreply.github.com> - 3.0.1-1
- Update Dart SDK

* Wed May 10 2023 Github Actions <github-actions@users.noreply.github.com> - 3.0.0-1
- Update Dart SDK

* Thu Mar 30 2023 Github Actions <github-actions@users.noreply.github.com> - 2.19.6-1
- Update Dart SDK

* Thu Mar 23 2023 Github Actions <github-actions@users.noreply.github.com> - 2.19.5-1
- Update Dart SDK

* Thu Mar 09 2023 Github Actions <github-actions@users.noreply.github.com> - 2.19.4-1
- Update Dart SDK

* Thu Mar 02 2023 Github Actions <github-actions@users.noreply.github.com> - 2.19.3-1
- Update Dart SDK

* Thu Feb 09 2023 Github Actions <github-actions@users.noreply.github.com> - 2.19.2-1
- Update Dart SDK

* Thu Feb 02 2023 Github Actions <github-actions@users.noreply.github.com> - 2.19.1-1
- Update Dart SDK

* Wed Jan 25 2023 Github Actions <github-actions@users.noreply.github.com> - 2.19.0-1
- Update Dart SDK

* Fri Jan 13 2023 Github Actions <github-actions@users.noreply.github.com> - 2.18.7-1
- Update Dart SDK

* Thu Dec 15 2022 Github Actions <github-actions@users.noreply.github.com> - 2.18.6-1
- Update Dart SDK

* Sun Nov 27 2022 Alberto Pedron <albertop2197@gmail.com> - 2.18.5-1
- Initial release
