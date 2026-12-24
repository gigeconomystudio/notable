# Maintainer: gigeconomystudio <368702741+gigeconomystudio@users.noreply.github.com>
#
# x86_64: Arch's own Wine build with one library (win32u.so) rebuilt from the matching
# source plus menu-bar-height.patch.
# aarch64: GE-Proton with that library, kernelbase and kernel32 rebuilt; see arm64/build-libs.
# Installs to /opt; the system Wine is untouched.
pkgname=notable
pkgver=11.23
pkgrel=2
_archrel=1
_ge=GE-Proton11-19
# The Wine and wine-staging commits that GE-Proton release uses.
_gewine=7f082c6bc0fefc57c20b6081f65046a22ee8441e
_gestaging=6cc805ea57132eeaf44764e9213823c9b8d0d300
_llvm=20261215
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
makedepends_aarch64=('autoconf' 'perl' 'python')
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
                "$_github/mstorsjo/llvm-mingw/releases/download/$_llvm/llvm-mingw-$_llvm-ucrt-ubuntu-22.04-aarch64.tar.xz")
sha256sums=('80b805acbb191255d81c026a9f9ae3a151dfdc52016811582378db3eafc86859'
            '2ecc28a8fcec97c102226037f1a8161329263142d498ac5eb1afbd9b6b28a800'
            '3bfc663e564bfc02fa15ac7e24341750b47eeaeddf215de42a8a064f0ccce64a'
            '767e38c4bd0d98becc2d612c5790d95809a2cf22c7a2ad8018bc128a2fd6e3ed')
sha256sums_x86_64=('b75cfc69e706f19c2b32dbf85cd72c1e1ac1035d591a050601e4833e31b713ee'
                   'b3eeee8837383b3eefb65e5b95851a2568d1dc54702cb100207dd0082b1a227f')
sha256sums_aarch64=('edc336d5538bec08a13a60a308ddf6b4062c0a39e5b5c01da627f44c08bf5a71'
                    'e6d1cf0b8ddbe7f113cc23366711746a4f0c60f485c070a990a530cfbc02f63d'
                    '228232c4d7dc8a889745842668c619b764166fc18c534a8b55cc89b315ce16b9'
                    '46fccc6412d5a0ac5e02047a545bba21c3db45abfa1c161119a1de2f7b8cb360'
                    '8285046ceb5fb848bcdb8db2bdaef075725453b128ab339f8d4498140dd62eb5')
prepare() {
  [ "$CARCH" = x86_64 ] || return 0  # arm64/build-libs applies its own patches
  patch -d "wine-$pkgver" -Np1 -i "$srcdir/menu-bar-height.patch"
}

build() {
  if [ "$CARCH" = aarch64 ]; then
    "$startdir/arm64/build-libs" "proton-ge-custom-$_ge" "wine-$_gewine" "wine-staging-$_gestaging" \
      "llvm-mingw-$_llvm-ucrt-ubuntu-22.04-aarch64" "$_ge-aarch64" arm64-libs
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
}

package() {
  "_package_$CARCH"
  install -Dm755 notable notable-setup -t "$pkgdir/usr/bin"
  install -Dm644 notable.desktop -t "$pkgdir/usr/share/applications"
  install -Dm644 menu-bar-height.patch -t "$pkgdir/usr/share/doc/$pkgname"
}
