# Maintainer: gigeconomystudio <368702741+gigeconomystudio@users.noreply.github.com>
#
# Arch's own Wine build with one library (win32u.so) rebuilt from the matching
# source plus menu-bar-height.patch. Installs to /opt; the system Wine is untouched.
pkgname=sessioncellar
pkgver=11.23
pkgrel=1
_archrel=1
pkgdesc="Runs your own copy of the Windows version of Ableton Live: patched Wine, launcher, setup"
arch=('x86_64')
url="https://github.com/gigeconomystudio/sessioncellar"
license=('LGPL-2.1-or-later')
depends=('alsa-lib' 'cabextract' 'desktop-file-utils' 'fontconfig' 'freetype2' 'gettext' 'glib2'
         'glibc' 'gnutls' 'gst-plugins-base' 'gst-plugins-good' 'hicolor-icon-theme' 'libgcc'
         'libpcap' 'libpulse' 'libunwind' 'libx11' 'libxcomposite' 'libxcursor' 'libxext' 'libxi'
         'libxinerama' 'libxkbcommon' 'libxrandr' 'ntsync-autoload' 'systemd-libs' 'unzip'
         'vulkan-icd-loader' 'wayland' 'winetricks' 'xdg-utils')
makedepends=('bison' 'flex')
optdepends=('imagemagick: app icon from your Live installation'
            'libnotify: show launcher errors as notifications')
options=('!strip' '!debug' '!lto' 'staticlibs')
_wine="wine-$pkgver-$_archrel-x86_64.pkg.tar.zst"
source=("https://archive.archlinux.org/packages/w/wine/$_wine"
        "https://dl.winehq.org/wine/source/11.x/wine-$pkgver.tar.xz"
        'menu-bar-height.patch'
        'sessioncellar'
        'sessioncellar-setup'
        'sessioncellar.desktop')
noextract=("$_wine")
sha256sums=('b75cfc69e706f19c2b32dbf85cd72c1e1ac1035d591a050601e4833e31b713ee'
            'b3eeee8837383b3eefb65e5b95851a2568d1dc54702cb100207dd0082b1a227f'
            '80b805acbb191255d81c026a9f9ae3a151dfdc52016811582378db3eafc86859'
            '2c3aebcbf9d2e76ce8eb7099f60eb247bedc1ecc9cad075c17f2ece769477e96'
            '416d06f9dfa8292032c758c97f58c45a13bc39be2dccb40720e7a6bcd6575ae1'
            '3574fa2bb5f00c992ba3dccdad702a699827a031310f60c630f5f413c474c4de')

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

  install -Dm755 sessioncellar sessioncellar-setup -t "$pkgdir/usr/bin"
  install -Dm644 sessioncellar.desktop -t "$pkgdir/usr/share/applications"
  install -Dm644 menu-bar-height.patch -t "$pkgdir/usr/share/doc/$pkgname"
  install -Dm644 "wine-$pkgver/COPYING.LIB" "wine-$pkgver/LICENSE" "wine-$pkgver/AUTHORS" \
    -t "$pkgdir/usr/share/licenses/$pkgname"
}
