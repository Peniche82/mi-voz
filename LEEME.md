# Mi Voz para Android

Tablero de comunicación con voz para pacientes. Funciona sin internet, usa el motor de voz de Android (Google TTS) y se controla por toque, control de Xbox, Joy-Con o barrido.

## Opción A: que GitHub compile el APK (sin instalar nada)

1. Crea un repositorio nuevo en GitHub (puede ser privado).
2. Sube el contenido de esta carpeta (incluida la carpeta `.github`).
3. Entra a la pestaña **Actions** del repositorio. El flujo **Compilar APK** corre solo con cada cambio en `main` (o dale **Run workflow**).
4. Cuando termine (unos 5 a 8 minutos), abre la ejecución y descarga **MiVoz-apk** en la sección *Artifacts*. Adentro viene `MiVoz.apk`.

## Opción B: compilar en tu computadora

Requisitos: Node 20 o más nuevo y Android Studio.

```
npm install
npm run sync
npx cap open android
```

En Android Studio: **Build > Build App Bundle(s) / APK(s) > Build APK(s)**. El APK queda en `android/app/build/outputs/apk/debug/app-debug.apk`.

## Instalar en la tableta

1. Pasa `MiVoz.apk` a la tableta (WhatsApp, Drive, cable o correo).
2. Ábrelo y acepta **Permitir instalar apps de esta fuente** cuando Android lo pida.
3. Abre **Mi Voz**. Arranca directo y dice "Listo, ya puedo hablar".

## Dejarla lista para el paciente

- **Voz**: Ajustes de Android > Sistema > Idioma > Salida de texto a voz: motor **Google**, idioma **Español (México)**. Si la app no muestra voces en español, en Ajustes de Mi Voz toca **Instalar voces**.
- **Que no se salga de la app**: Ajustes de Android > Seguridad > **Fijar aplicación** (o "Fijar pantalla"). Luego, en apps recientes, toca el ícono de Mi Voz > Fijar.
- **Pantalla**: la app la mantiene encendida mientras está abierta.
- **Volumen**: al máximo y sin modo No molestar.
- **Control**: emparéjalo por Bluetooth en Ajustes de Android. El botón B o Atrás ya no cierra la app.

## Cambiar la app

El código está en `src/index.html`. Después de editarlo, `npm run sync` (o sube el cambio a GitHub y se compila solo).
