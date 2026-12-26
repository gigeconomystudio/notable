# Maintainer: gigeconomystudio <368702741+gigeconomystudio@users.noreply.github.com>
#
# x86_64: Arch's own Wine build with one library (win32u.so) rebuilt from the matching
# source plus menu-bar-height.patch.
# aarch64: GE-Proton with that library, five more and the FEX emulator rebuilt; see
# arm64/build-libs and arm64/build-fex.
# Installs to /opt; the system Wine is untouched.
pkgname=notable
pkgver=11.23
pkgrel=6
_archrel=1
_ge=GE-Proton11-19
# The Wine and wine-staging commits that GE-Proton release uses.
_gewine=7f082c6bc0fefc57c20b6081f65046a22ee8441e
_gestaging=6cc805ea57132eeaf44764e9213823c9b8d0d300
_llvm=20261215
# The FEX commit that GE-Proton release uses, and the libraries that commit is built with.
_fex=8d41b19f6c16bd2737722db1fc3230b1c2cc902f
_fexlibs=('fmtlib/fmt/c07e2aa4b130b4fd359a1c6455a5201b17af01fa'
          'ericniebler/range-v3/ca1388fb9da8e69314dda222dc7b139ca84e092f'
          'FEX-Emu/rpmalloc/ed227446afce6ff505b312bae1e10a3daaeeea39'
          'martinus/unordered_dense/3234af2c03549bc85656bfd3a86993bf1cd8aef1'
          'Cyan4973/xxHash/e626a72bc2321cd320e953a0ccf1584cad60f363'
          'Sonicadvance1/cpp-optparse/9f94388a339fcbb0bc95c17768eb786c85988f6e')
pkgdesc="Runs your own copy of the Windows version of Ableton Live: patched Wine, launcher, setup"
arch=('x86_64' 'aarch64')
url="https://github.com/gigeconomystudio/notable"
license=('LGPL-2.1-or-later')
depends=('alsa-lib' 'cabextract' 'desktop-file-utils' 'fontconfig' 'freetype2' 'gettext' 'glib2'
         'glibc' 'gnutls' 'gst-plugins-base' 'gst-plugins-good' 'hicolor-icon-theme' 'libgcc'
         'libpcap' 'libpulse' 'libunwind' 'libx11' 'libxcomposite' 'libxcursor' 'libxext' 'libxi'
         'libxinerama' 'libxkbcommon' 'libxrandr' 'systemd-libs' 'unzip'
         'vulkan-icd-loader' 'wayland' 'xdg-utils')
depends_x86_64=('ntsync-autoload' 'winetricks')
depends_aarch64=('curl' 'python')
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
sha256sums=('80b805acbb191255d81c026a9f9ae3a151dfdc52016811582378db3eafc86859'
            'b5209b31a3fa2fb9a31d1d1ec54c39df5d5f66bfe13978044f35e40acd328497'
            '6c37e14e88a9013cf682bf58e3e8054b2173a7cee6b8d0dc3eb8bb26709df692'
            '767e38c4bd0d98becc2d612c5790d95809a2cf22c7a2ad8018bc128a2fd6e3ed')
sha256sums_x86_64=('b75cfc69e706f19c2b32dbf85cd72c1e1ac1035d591a050601e4833e31b713ee'
                   'b3eeee8837383b3eefb65e5b95851a2568d1dc54702cb100207dd0082b1a227f')
sha256sums_aarch64=('edc336d5538bec08a13a60a308ddf6b4062c0a39e5b5c01da627f44c08bf5a71'
                    'e6d1cf0b8ddbe7f113cc23366711746a4f0c60f485c070a990a530cfbc02f63d'
                    '228232c4d7dc8a889745842668c619b764166fc18c534a8b55cc89b315ce16b9'
                    '46fccc6412d5a0ac5e02047a545bba21c3db45abfa1c161119a1de2f7b8cb360'
                    '8285046ceb5fb848bcdb8db2bdaef075725453b128ab339f8d4498140dd62eb5'
                    '4d96a4f1b434063ed4f108bdea2f58699117ad7c794b2988fe15f6a29a8f32be'
                    'e0099a9035521b29523915fae2e5f1b38229df896191e4a046f7b0d55a45c7d2'
                    '57a6fca5d60a85b84e8efecc62f0ca064e6b1f89b97b513284fe7f5bd43d49eb'
                    'f14761cc0c8976aed669475087021661f269699ef8297885b665eed4b764b087'
                    'aa68d77ef88475db710bf647017f5ccb13ceec6f55f3defa37e995b043eb990b'
                    '34e71c085636fbc1726482996d92719d0a16e6a6097970ecf2990a27b3821162'
                    '68e6b500890270517d226abbc3610135de1600ddde29f44c9b68cca5e2a17f60')
prepare() {
  [ "$CARCH" = x86_64 ] || return 0  # arm64/build-libs applies its own patches
  patch -d "wine-$pkgver" -Np1 -i "$srcdir/menu-bar-height.patch"
}

build() {
  if [ "$CARCH" = aarch64 ]; then
    "$startdir/arm64/build-libs" "proton-ge-custom-$_ge" "wine-$_gewine" "wine-staging-$_gestaging" \
      "llvm-mingw-$_llvm-ucrt-ubuntu-22.04-aarch64" "$_ge-aarch64" arm64-libs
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
  install -m755 "$startdir/arm64/wine" "$root/bin/wine"
  ln -s wine "$root/bin/wineserver"
  install -Dm644 "$startdir"/arm64/*.patch -t "$pkgdir/usr/share/doc/$pkgname"
  install -Dm644 "$wine/COPYING.LIB" "$wine/LICENSE" "$wine/AUTHORS" -t "$pkgdir/usr/share/licenses/$pkgname"
  install -Dm644 "$_ge-aarch64"/LICENSE* "$_ge-aarch64"/PATENTS* -t "$pkgdir/usr/share/licenses/$pkgname/proton"
  install -Dm644 "FEX-$_fex/LICENSE" -t "$pkgdir/usr/share/licenses/$pkgname/fex"
}

package() {
  "_package_$CARCH"
  install -Dm755 notable notable-setup -t "$pkgdir/usr/bin"
  install -Dm644 notable.desktop -t "$pkgdir/usr/share/applications"
  install -Dm644 menu-bar-height.patch -t "$pkgdir/usr/share/doc/$pkgname"
}
