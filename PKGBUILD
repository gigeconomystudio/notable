# Maintainer: gigeconomystudio <368702741+gigeconomystudio@users.noreply.github.com>
#
# Arch's own Wine build with one library (win32u.so) rebuilt from the matching
# source plus menu-bar-height.patch. Installs to /opt; the system Wine is untouched.
pkgname=notable
pkgver=11.23
pkgrel=1
_archrel=1
pkgdesc="Runs your own copy of the Windows version of Ableton Live: patched Wine, launcher, setup"
arch=('x86_64')
url="https://github.com/gigeconomystudio/notable"
license=('LGPL-2.1-or-later')
depends=('alsa-lib' 'cabextract' 'desktop-file-utils' 'fontconfig' 'freetype2' 'gettext' 'glib2'
         'glibc' 'gnutls' 'gst-plugins-base' 'gst-plugins-good' 'hicolor-icon-theme' 'libgcc'
         'libpcap' 'libpulse' 'libunwind' 'libx11' 'libxcomposite' 'libxcursor' 'libxext' 'libxi'
         'libxinerama' 'libxkbcommon' 'libxrandr' 'ntsync-autoload' 'systemd-libs' 'unzip'
         'vulkan-icd-loader' 'wayland' 'winetricks' 'xdg-utils')
makedepends=('bison' 'flex')
optdepends=('imagemagick: app icon from your Live installation'
            'libnotify: show launcher errors as notifications')
# The note-taking app Notable also installs /usr/bin/notable.
conflicts=('notable-bin' 'notable-insiders-bin' 'notable-insiders-electron')
options=('!strip' '!debug' '!lto' 'staticlibs')
_wine="wine-$pkgver-$_archrel-x86_64.pkg.tar.zst"
source=("https://archive.archlinux.org/packages/w/wine/$_wine"
        "https://dl.winehq.org/wine/source/11.x/wine-$pkgver.tar.xz"
        'menu-bar-height.patch'
        'notable'
        'notable-setup'
        'notable.desktop')
noextract=("$_wine")
sha256sums=('b75cfc69e706f19c2b32dbf85cd72c1e1ac1035d591a050601e4833e31b713ee'
            'b3eeee8837383b3eefb65e5b95851a2568d1dc54702cb100207dd0082b1a227f'
            '80b805acbb191255d81c026a9f9ae3a151dfdc52016811582378db3eafc86859'
            'c6498789c1c0325ed9ee5332867cddc059516bf2a12fe021bfabeda94d2465bb'
            'dd9361fe56819b16c38e851f48731ad7d5b4443fcb5977a30044b69fab56c709'
            '767e38c4bd0d98becc2d612c5790d95809a2cf22c7a2ad8018bc128a2fd6e3ed')

prepare() {
  patch -d "wine-$pkgver" -Np1 -i "$srcdir/menu-bar-height.patch"
}

build() {
  mkdir -p build
  cd build
  # Only a Unix library is built, so no Windows cross-compiler is needed.
  "../wine-$pkgver/configure" --prefix=/usr --libdir=/usr/lib --enable-win64 \
    --without-mingw --disable-tests --enable-build-id
  make dlls/win32u/win32u.so
}

check() {
  # The rebuilt library has to export exactly what Arch's does.
  bsdtar -xOf "$_wine" usr/lib/wine/x86_64-unix/win32u.so > win32u.arch.so
  diff <(nm -D --defined-only win32u.arch.so | awk '{print $NF}' | sort) \
       <(nm -D --defined-only build/dlls/win32u/win32u.so | awk '{print $NF}' | sort)
}

package() {
  local root="$pkgdir/opt/$pkgname"
  install -d "$root"
  bsdtar -xf "$_wine" -C "$root" --strip-components=1 \
    usr/bin/wine usr/bin/wineserver usr/lib/wine usr/share/wine
  find "$root/lib/wine" -name '*.a' -delete
  strip --strip-unneeded -o win32u.stripped.so build/dlls/win32u/win32u.so
  install -m755 win32u.stripped.so "$root/lib/wine/x86_64-unix/win32u.so"

  install -Dm755 notable notable-setup -t "$pkgdir/usr/bin"
  install -Dm644 notable.desktop -t "$pkgdir/usr/share/applications"
  install -Dm644 menu-bar-height.patch -t "$pkgdir/usr/share/doc/$pkgname"
  install -Dm644 "wine-$pkgver/COPYING.LIB" "wine-$pkgver/LICENSE" "wine-$pkgver/AUTHORS" \
    -t "$pkgdir/usr/share/licenses/$pkgname"
}
