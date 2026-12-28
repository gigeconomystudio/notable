# Maintainer: Eric Michaud / Gig Economy <368702741+gigeconomystudio@users.noreply.github.com>
#
# x86_64: Arch's own Wine build with one library (win32u.so) rebuilt from the matching
# source plus menu-bar-height.patch.
# aarch64: GE-Proton with that library, seven more and the FEX emulator rebuilt; see
# arm64/build-libs and arm64/build-fex.
# Installs to /opt; the system Wine is untouched.
pkgname=notable
pkgver=11.23
pkgrel=22
_archrel=1
_ge=GE-Proton11-20
# The Wine and wine-staging commits that GE-Proton release uses.
_gewine=1d4d61c60193012ae453001e4fe90708e13cbd49
_gestaging=6cc805ea57132eeaf44764e9213823c9b8d0d300
_llvm=20261215
# The FEX commit that GE-Proton release uses, and the libraries that commit is built with.
_fex=1a5f14aa06f4afc078faaf7ac24455f6da3680b3
_fexlibs=('fmtlib/fmt/c07e2aa4b130b4fd359a1c6455a5201b17af01fa'
          'ericniebler/range-v3/ca1388fb9da8e69314dda222dc7b139ca84e092f'
          'FEX-Emu/rpmalloc/ed227446afce6ff505b312bae1e10a3daaeeea39'
          'martinus/unordered_dense/3234af2c03549bc85656bfd3a86993bf1cd8aef1'
          'Cyan4973/xxHash/e626a72bc2321cd320e953a0ccf1584cad60f363'
          'Sonicadvance1/cpp-optparse/9f94388a339fcbb0bc95c17768eb786c85988f6e')
# PipeASIO, the low-latency sound driver (ARM64 only, x86_64 has not been tested).
_pipeasio=c88d61a888658bc8ef2f92969917115bcfa773bb
pkgdesc="Run your own copy of Ableton Live 12 (Windows version) on Omarchy: patched Wine, launcher, setup"
arch=('x86_64' 'aarch64')
url="https://github.com/gigeconomystudio/notable"
license=('LGPL-2.1-or-later')
[ "${CARCH:-}" != aarch64 ] || license+=('GPL-3.0-or-later')  # PipeASIO
depends=('alsa-lib' 'cabextract' 'desktop-file-utils' 'fontconfig' 'freetype2' 'gettext' 'glib2'
         'glibc' 'gnutls' 'gst-plugins-base' 'gst-plugins-good' 'hicolor-icon-theme' 'libgcc'
         'libpcap' 'libpulse' 'libunwind' 'libx11' 'libxcomposite' 'libxcursor' 'libxext' 'libxi'
         'libxinerama' 'libxkbcommon' 'libxrandr' 'systemd-libs' 'unzip'
         'vulkan-icd-loader' 'wayland' 'xdg-utils')
depends_x86_64=('ntsync-autoload' 'winetricks')
depends_aarch64=('curl' 'libpipewire' 'libxdamage' 'python')
makedepends=('bison' 'flex')
makedepends_aarch64=('autoconf' 'cmake' 'perl' 'python')
optdepends=('imagemagick: app icon from your Live installation'
            'libnotify: show launcher errors as notifications')
optdepends_aarch64=('aurora-userpages: needed on Apple computers, which use 16K memory pages')
# The note-taking app Notable also installs /usr/bin/notable.
conflicts=('notable-bin' 'notable-insiders-bin' 'notable-insiders-electron')
options=('!strip' '!debug' '!lto' 'staticlibs')
_wine="wine-$pkgver-$_archrel-x86_64.pkg.tar.zst"
source=('menu-bar-height.patch'
        'notable'
        'notable-setup'
        'notable.desktop')
source_x86_64=("https://archive.archlinux.org/packages/w/wine/$_wine"
               "https://dl.winehq.org/wine/source/11.x/wine-$pkgver.tar.xz")
_github=https://github.com
source_aarch64=("$_github/GloriousEggroll/proton-ge-custom/releases/download/$_ge/$_ge-aarch64.tar.gz"
                "ge-source-$_ge.tar.gz::$_github/GloriousEggroll/proton-ge-custom/archive/refs/tags/$_ge.tar.gz"
                "ge-wine-$_gewine.tar.gz::$_github/ValveSoftware/wine/archive/$_gewine.tar.gz"
                "ge-staging-$_gestaging.tar.gz::$_github/wine-staging/wine-staging/archive/$_gestaging.tar.gz"
                "$_github/mstorsjo/llvm-mingw/releases/download/$_llvm/llvm-mingw-$_llvm-ucrt-ubuntu-22.04-aarch64.tar.xz"
                "fex-$_fex.tar.gz::$_github/FEX-Emu/FEX/archive/$_fex.tar.gz")
for _l in "${_fexlibs[@]}"; do
  _n=${_l#*/} _n=${_n%/*}
  source_aarch64+=("fex-${_n,,}-${_l##*/}.tar.gz::$_github/${_l%/*}/archive/${_l##*/}.tar.gz")
done
source_aarch64+=("pipeasio-$_pipeasio.tar.gz::$_github/M0n7y5/pipeasio/archive/$_pipeasio.tar.gz")
sha256sums=('80b805acbb191255d81c026a9f9ae3a151dfdc52016811582378db3eafc86859'
            'ea9025cc79e5e6a042c46c3c372d68256780d3b218125e63ce41f824f2d84b37'
            '516798d1d33a2618634787f26ec9c0233d093ef257fa2bc29c892db1ea27628d'
            '767e38c4bd0d98becc2d612c5790d95809a2cf22c7a2ad8018bc128a2fd6e3ed')
sha256sums_x86_64=('b75cfc69e706f19c2b32dbf85cd72c1e1ac1035d591a050601e4833e31b713ee'
                   'b3eeee8837383b3eefb65e5b95851a2568d1dc54702cb100207dd0082b1a227f')
sha256sums_aarch64=('bc8b7ad6aba1995cd80f232e90b192dba5a56321fa753f6cedcaa60e56da9cb5'
                    'ed13297465cd0e4308d89fff146d08a78812859b2b2326c8996d768f23bbd1a2'
                    '7a3a6f288405e3fe4f915c6ea918614dbf72270e2c44a6eec420804a57bc1ed9'
                    '46fccc6412d5a0ac5e02047a545bba21c3db45abfa1c161119a1de2f7b8cb360'
                    '8285046ceb5fb848bcdb8db2bdaef075725453b128ab339f8d4498140dd62eb5'
                    '118341dbbcd03ac75a58da5e974422a5ad6c64316ff07e04125069444374cb53'
                    'e0099a9035521b29523915fae2e5f1b38229df896191e4a046f7b0d55a45c7d2'
                    '57a6fca5d60a85b84e8efecc62f0ca064e6b1f89b97b513284fe7f5bd43d49eb'
                    'f14761cc0c8976aed669475087021661f269699ef8297885b665eed4b764b087'
                    'aa68d77ef88475db710bf647017f5ccb13ceec6f55f3defa37e995b043eb990b'
                    '34e71c085636fbc1726482996d92719d0a16e6a6097970ecf2990a27b3821162'
                    '68e6b500890270517d226abbc3610135de1600ddde29f44c9b68cca5e2a17f60'
                    '8b6dbaa9837f31877ee0e919398ffe57d591fc282da27d2c7805bdfb7cb27660')
prepare() {
  [ "$CARCH" = x86_64 ] || return 0  # arm64/build-libs applies its own patches
  patch -d "wine-$pkgver" -Np1 -i "$srcdir/menu-bar-height.patch"
}

build() {
  if [ "$CARCH" = aarch64 ]; then
    "$startdir/arm64/build-libs" "proton-ge-custom-$_ge" "wine-$_gewine" "wine-staging-$_gestaging" \
      "llvm-mingw-$_llvm-ucrt-ubuntu-22.04-aarch64" "$_ge-aarch64" arm64-libs
    PIPEASIO_GIT_COMMIT=$_pipeasio "$startdir/arm64/build-asio" "pipeasio-$_pipeasio" "proton-ge-custom-$_ge" \
      "llvm-mingw-$_llvm-ucrt-ubuntu-22.04-aarch64" arm64-libs
    "$startdir/arm64/build-fex" "$srcdir" "llvm-mingw-$_llvm-ucrt-ubuntu-22.04-aarch64" "$_ge-aarch64" arm64-libs
    return
  fi
  mkdir -p build
  cd build
  # Only a Unix library is built, so no Windows cross-compiler is needed.
  "../wine-$pkgver/configure" --prefix=/usr --libdir=/usr/lib --enable-win64 \
    --without-mingw --disable-tests --enable-build-id
  make dlls/win32u/win32u.so
}

check() {
  [ "$CARCH" = x86_64 ] || return 0  # arm64/build-libs does the same check
  # The rebuilt library has to export exactly what Arch's does.
  bsdtar -xOf "$_wine" usr/lib/wine/x86_64-unix/win32u.so > win32u.arch.so
  diff <(nm -D --defined-only win32u.arch.so | awk '{print $NF}' | sort) \
       <(nm -D --defined-only build/dlls/win32u/win32u.so | awk '{print $NF}' | sort)
}

_package_x86_64() {
  local root="$pkgdir/opt/$pkgname"
  install -d "$root"
  bsdtar -xf "$_wine" -C "$root" --strip-components=1 \
    usr/bin/wine usr/bin/wineserver usr/lib/wine usr/share/wine
  find "$root/lib/wine" -name '*.a' -delete
  strip --strip-unneeded -o win32u.stripped.so build/dlls/win32u/win32u.so
  install -m755 win32u.stripped.so "$root/lib/wine/x86_64-unix/win32u.so"
  install -Dm644 "wine-$pkgver/COPYING.LIB" "wine-$pkgver/LICENSE" "wine-$pkgver/AUTHORS" \
    -t "$pkgdir/usr/share/licenses/$pkgname"
}

_package_aarch64() {
  local root="$pkgdir/opt/$pkgname" wine="proton-ge-custom-$_ge/wine"
  install -d "$root/bin"
  cp -a --reflink=auto "$_ge-aarch64" "$root/proton"
  chmod -R u+w,go=u-w "$root/proton"
  cp -f arm64-libs/aarch64-windows/* "$root/proton/files/lib/wine/aarch64-windows/"
  cp -f arm64-libs/i386-windows/* "$root/proton/files/lib/wine/i386-windows/"
  cp -f arm64-libs/aarch64-unix/* "$root/proton/files/lib/wine/aarch64-unix/"
  # DXVK checks the clock in a loop at the end of each wait for the screen, unless it does not find this function.
  # Without the loop it only sleeps, which is accurate on Linux. See docs/NOTES.md.
  local dll
  for dll in dxgi d3d11 d3d9; do
    dll="$root/proton/files/lib/wine/dxvk/aarch64-windows/$dll.dll"
    LC_ALL=C sed -i 's/NtQueryTimerResolution\x00/NtQueryTimerResolutioX\x00/g' "$dll"
    [ "$(LC_ALL=C grep -ao 'NtQueryTimerResolutioX' "$dll" | wc -l)" = 2 ] || { echo "DXVK has changed: $dll" >&2; return 1; }
  done
  install -m755 "$startdir/arm64/wine" "$root/bin/wine"
  install -m755 "$startdir/arm64/sound-priority" "$root/bin/sound-priority"
  ln -s wine "$root/bin/wineserver"
  install -Dm644 "$startdir"/arm64/*.patch -t "$pkgdir/usr/share/doc/$pkgname"
  install -Dm644 "$wine/COPYING.LIB" "$wine/LICENSE" "$wine/AUTHORS" -t "$pkgdir/usr/share/licenses/$pkgname"
  install -Dm644 "$_ge-aarch64"/LICENSE* "$_ge-aarch64"/PATENTS* -t "$pkgdir/usr/share/licenses/$pkgname/proton"
  install -Dm644 "FEX-$_fex/LICENSE" -t "$pkgdir/usr/share/licenses/$pkgname/fex"
  install -Dm644 "pipeasio-$_pipeasio/COPYING" -t "$pkgdir/usr/share/licenses/$pkgname/pipeasio"
}

package() {
  "_package_$CARCH"
  install -Dm755 notable notable-setup -t "$pkgdir/usr/bin"
  install -Dm644 notable.desktop -t "$pkgdir/usr/share/applications"
  install -Dm644 menu-bar-height.patch -t "$pkgdir/usr/share/doc/$pkgname"
}
