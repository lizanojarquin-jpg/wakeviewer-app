# WakeViewer

App de escritorio remoto para Windows, Mac y Android. Es una versión modificada de [RustDesk 1.5.5](https://github.com/rustdesk/rustdesk/tree/1.5.5), hecha de forma independiente: no pertenece a RustDesk ni a Purslane Tech, y ellos no dan soporte de esta app.

## Qué cambia respecto a RustDesk
Todo está en [`marca/aplicar.py`](marca/aplicar.py), aplicado el 17 de diciembre de 2026:
- nombre, iconos y colores;
- servidor de conexión y llave pública de WakeViewer;
- sin inicio de sesión de cuentas, porque este servidor no lo ofrece.

Código de partida: rustdesk `c8fcee54fa301850cbe22190e0c2dc38ba4f67bf` y hbb_common `4aa4ed26519b15ede45ca3fa5b955c687b4cd3ae`.

## Compilar
En la pestaña **Actions**, ejecuta **WakeViewer**. Los instaladores quedan como archivos de la ejecución. Para Android hacen falta los secretos `ANDROID_SIGNING_KEY`, `ANDROID_ALIAS`, `ANDROID_KEY_STORE_PASSWORD` y `ANDROID_KEY_PASSWORD`.

## Privacidad
La app se conecta al servidor de WakeViewer para que dos equipos se encuentren y, si no logran conexión directa, para retransmitir la sesión cifrada. El servidor ve el ID y la dirección IP de cada equipo. Nadie puede entrar a un equipo sin su contraseña o sin que la persona lo acepte.

## Licencia
[AGPL-3.0](LICENCE), la misma de RustDesk. Copyright © Purslane Tech Pte. Ltd. y colaboradores de RustDesk; modificaciones de WakeViewer bajo la misma licencia.
