"""Convierte el codigo oficial de RustDesk 1.5.5 en WakeViewer.
Uso, desde la raiz del repositorio y sobre codigo sin modificar:  python marca/aplicar.py <url del repositorio>
Cada cambio comprueba cuantas veces aparece el texto: si una version nueva lo mueve, se detiene."""
import pathlib, re, sys
from PIL import Image, ImageDraw

REPO = sys.argv[1].rstrip('/')
NOMBRE, ID = 'WakeViewer', 'com.wakeviewer.app'
SERVIDOR = 'wakeviewer.srv1734659.hstgr.cloud'
LLAVE = 'NgcdrWY6jXYWMho1eyHaB3YW3FFTm7sLJsBoPcj3VCg='  # publica

def cambiar(ruta, *pares):
    p = pathlib.Path(ruta); s = p.read_bytes().decode('utf-8')
    for viejo, nuevo, veces in pares:
        n = s.count(viejo)
        if n != veces: sys.exit(f'{ruta}: esperaba {veces} y hay {n}: {viejo!r}')
        s = s.replace(viejo, nuevo)
    p.write_bytes(s.encode('utf-8'))

# Nombre, servidor y llave. El resto del programa toma el nombre de APP_NAME.
cambiar('libs/hbb_common/src/config.rs',
    ('APP_NAME: RwLock<String> = RwLock::new("RustDesk".to_owned())', f'APP_NAME: RwLock<String> = RwLock::new("{NOMBRE}".to_owned())', 1),
    ('PROD_RENDEZVOUS_SERVER: RwLock<String> = RwLock::new("".to_owned())', f'PROD_RENDEZVOUS_SERVER: RwLock<String> = RwLock::new("{SERVIDOR}".to_owned())', 1),
    ('&["rs-ny.rustdesk.com"]', f'&["{SERVIDOR}"]', 1),
    ('"OeVuKk5nlHiXp+APNn0Y3pC1Iwpwn44JGqrQCsWqmBw="', f'"{LLAVE}"', 1),
    # Sin servidor de cuentas: se oculta el inicio de sesion, que aqui no existe.
    ('HARD_SETTINGS: RwLock<HashMap<String, String>> = Default::default()', 'HARD_SETTINGS: RwLock<HashMap<String, String>> = RwLock::new(HashMap::from([("disable-account".to_owned(), "Y".to_owned())]))', 1))

# Windows
cambiar('flutter/windows/runner/Runner.rc',
    ('"CompanyName", "Purslane Tech Pte. Ltd."', f'"CompanyName", "{NOMBRE}"', 1),
    ('"FileDescription", "RustDesk Remote Desktop"', f'"FileDescription", "{NOMBRE}"', 1),
    ('"InternalName", "rustdesk"', f'"InternalName", "{NOMBRE}"', 1),
    ('"OriginalFilename", "rustdesk.exe"', f'"OriginalFilename", "{NOMBRE}.exe"', 1),
    ('"ProductName", "RustDesk"', f'"ProductName", "{NOMBRE}"', 1))
cambiar('flutter/windows/runner/main.cpp', ('app_name = L"RustDesk"', f'app_name = L"{NOMBRE}"', 1))
for f in ('Cargo.toml', 'libs/portable/Cargo.toml'):
    cambiar(f, ('ProductName = "RustDesk"', f'ProductName = "{NOMBRE}"', 1), ('FileDescription = "RustDesk Remote Desktop"', f'FileDescription = "{NOMBRE}"', 1),
            ('OriginalFilename = "rustdesk.exe"', f'OriginalFilename = "{NOMBRE}.exe"', 1))

# macOS
cambiar('flutter/macos/Runner/Configs/AppInfo.xcconfig', ('PRODUCT_NAME = RustDesk', f'PRODUCT_NAME = {NOMBRE}', 1), ('com.carriez.flutterHbb', ID, 1))
cambiar('flutter/macos/Runner.xcodeproj/project.pbxproj', ('RustDesk.app', f'{NOMBRE}.app', 4), ('PRODUCT_BUNDLE_IDENTIFIER = com.carriez.rustdesk;', f'PRODUCT_BUNDLE_IDENTIFIER = {ID};', 3))
cambiar('flutter/macos/Runner.xcodeproj/xcshareddata/xcschemes/Runner.xcscheme', ('RustDesk.app', f'{NOMBRE}.app', 4))
cambiar('flutter/macos/Runner/Base.lproj/MainMenu.xib', ('customModule="RustDesk"', f'customModule="{NOMBRE}"', 2))
cambiar('flutter/macos/Runner/Info.plist', ('com.carriez.rustdesk', ID, 1), ('<string>rustdesk</string>', f'<string>{NOMBRE.lower()}</string>', 1))
cambiar('build.py', ("Products/Release/RustDesk.app/Contents/MacOS/')", f"Products/Release/{NOMBRE}.app/Contents/MacOS/')", 1))

# Android: cambia el identificador, no el paquete de Kotlin.
A = 'flutter/android/app/'
cambiar(A + 'build.gradle', ('applicationId "com.carriez.flutter_hbb"', f'applicationId "{ID}"', 1))
cambiar(A + 'src/main/AndroidManifest.xml', ('android:label="RustDesk"', f'android:label="{NOMBRE}"', 1), ('android:label="RustDesk Input"', f'android:label="{NOMBRE}: control"', 1),
        ('android:scheme="rustdesk"', f'android:scheme="{NOMBRE.lower()}"', 1))
cambiar(A + 'src/main/res/values/strings.xml', ('RustDesk', NOMBRE, 3))
K = A + 'src/main/kotlin/com/carriez/flutter_hbb/'
cambiar(K + 'MainService.kt', ('DEFAULT_NOTIFY_TITLE = "RustDesk"', f'DEFAULT_NOTIFY_TITLE = "{NOMBRE}"', 1), ('channelId = "RustDesk"', f'channelId = "{NOMBRE}"', 1), ('"RustDesk Service', f'"{NOMBRE} Service', 2))
cambiar(K + 'BootReceiver.kt', ('"RustDesk is Open"', f'"{NOMBRE} está abierto"', 1))

# Interfaz: titulo, colores y enlace al codigo fuente. El aviso de autoria y "Con tecnologia de RustDesk" se conservan.
cambiar('flutter/lib/desktop/widgets/tabbar_widget.dart', ('"RustDesk",', f'"{NOMBRE}",', 1))
cambiar('flutter/lib/desktop/pages/desktop_setting_page.dart', ("'https://rustdesk.com/privacy.html'", f"'{REPO}#privacidad'", 1), ("'https://rustdesk.com'", f"'{REPO}'", 1), ('0xFF2c8cff', '0xFF5A3CC0', 1))
cambiar('flutter/lib/desktop/pages/install_page.dart', ("'https://rustdesk.com/privacy.html'", f"'{REPO}#privacidad'", 2))
cambiar('flutter/lib/desktop/pages/desktop_home_page.dart', ('Color.fromARGB(255, 226, 66, 188)', 'Color(0xFF5A3CC0)', 1), ('Color.fromARGB(255, 244, 114, 124)', 'Color(0xFF39237A)', 1))
corto = REPO.replace('https://', '')
cambiar('flutter/lib/mobile/pages/settings_page.dart', ("'https://rustdesk.com/privacy.html'", f"'{REPO}#privacidad'", 1), ("'https://rustdesk.com/'", f"'{REPO}'", 2), ("Text('rustdesk.com'", f"Text('{corto}'", 2))
cambiar('flutter/lib/common.dart', ('Color(0xFF0071FF)', 'Color(0xFF5A3CC0)', 1), ('Color(0x770071FF)', 'Color(0x775A3CC0)', 1), ('Color(0xAA0071FF)', 'Color(0xAA5A3CC0)', 1), ('Color(0xFF2C8CFF)', 'Color(0xFF5A3CC0)', 2))
cambiar('flutter/lib/desktop/pages/server_page.dart', ('Color(0xff0071ff)', 'Color(0xff5a3cc0)', 1))

# Iconos, dibujados a partir de marca/icono.svg
def dibujo(n, fondo=True, escala=1.0, color=None, radio=20):
    g = n * 4; im = Image.new('RGBA', (g, g)); d = ImageDraw.Draw(im); k = g / 64 * escala; m = g * (1 - escala) / 2
    q = lambda *v: [m + x * k for x in v]
    sol, linea = color or (255, 182, 56, 255), color or (255, 255, 255, 255)
    if fondo: d.rounded_rectangle(q(0, 0, 64, 64), radio * k, fill=(57, 35, 122, 255))
    d.pieslice(q(14, 22, 50, 58), 180, 360, fill=sol)
    def trazo(x1, y1, x2, y2, c):
        d.line(q(x1, y1, x2, y2), fill=c, width=round(5 * k))
        for x, y in ((x1, y1), (x2, y2)): d.ellipse(q(x - 2.5, y - 2.5, x + 2.5, y + 2.5), fill=c)
    trazo(14, 48, 50, 48, linea); trazo(32, 10, 32, 15, sol); trazo(14, 18, 18, 22, sol); trazo(50, 18, 46, 22, sol)
    return im.resize((n, n), Image.LANCZOS)
ICO = [(x, x) for x in (16, 20, 24, 32, 40, 48, 64, 96, 128, 256)]
dibujo(1024).save('res/icon.png'); dibujo(1024, escala=.82).save('res/mac-icon.png')
for f in ('res/icon.ico', 'flutter/windows/runner/resources/app_icon.ico'): dibujo(256).save(f, sizes=ICO)
dibujo(32).save('res/tray-icon.ico', sizes=[(32, 32)])
for f, n in (('32x32', 32), ('64x64', 64), ('128x128', 128), ('128x128@2x', 256)): dibujo(n).save(f'res/{f}.png')
dibujo(1024, escala=.82).save('flutter/macos/Runner/AppIcon.icns')
dibujo(60, fondo=False, color=(0, 0, 0, 255)).save('res/mac-tray-dark-x2.png'); dibujo(48, fondo=False, color=(255, 255, 255, 255)).save('res/mac-tray-light-x2.png')
svg = pathlib.Path('marca/icono.svg').read_text('utf-8')
for f in ('res/scalable.svg', 'res/logo.svg', 'flutter/assets/icon.svg'): pathlib.Path(f).write_text(svg, 'utf-8', newline='\n')
dibujo(512).save('flutter/assets/icon.png')
R = pathlib.Path(A + 'src/main/res')
for carpeta, n in (('mdpi', 48), ('hdpi', 72), ('xhdpi', 96), ('xxhdpi', 144), ('xxxhdpi', 192)):
    c = R / f'mipmap-{carpeta}'
    dibujo(n).save(c / 'ic_launcher.png'); dibujo(n, radio=32).save(c / 'ic_launcher_round.png')
    dibujo(n * 9 // 4, fondo=False, escala=.62).save(c / 'ic_launcher_foreground.png')
    dibujo(n // 2, fondo=False, color=(255, 255, 255, 255)).save(c / 'ic_stat_logo.png')
cambiar(A + 'src/main/res/values/ic_launcher_background.xml', ('#ffffff', '#39237a', 1))
print('Marca aplicada')
