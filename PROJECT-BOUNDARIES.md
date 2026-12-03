# Límites del repositorio — Mínimo Android

Este repositorio contiene exclusivamente la aplicación Android **Mínimo**: proyecto Gradle, Kotlin/Jetpack Compose, catálogo de comercios, búsqueda de productos, precios e historial local.

## Proyecto separado: EL SIN NOMBRE

El videojuego web 3D **EL SIN NOMBRE** vive en otro repositorio:
https://github.com/bonillamarquezpablo-lab/Minimo-android

Su motor Babylon.js, mundo/islas, NPC, fauna, Inspector Center, recursos GLB/GLTF, Service Worker y publicación GitHub Pages pertenecen únicamente a ese repositorio. No se deben copiar aquí.

## Aclaración sobre GAME España

Las referencias a `GAME`, `GameSpain` o al complemento de GAME en el código de Mínimo identifican a **GAME España como comercio minorista** para consultar precios de videojuegos y consolas. Son lógica comercial de la aplicación de comparación de precios; no son módulos ni recursos de EL SIN NOMBRE.

## Protección automática

`tools/check_repository_boundary.py` verifica los archivos versionados y falla si aparecen en este repositorio rutas o modelos propios del videojuego. El workflow `.github/workflows/repository-boundary-check.yml` ejecuta la comprobación en cada PR y en los cambios de `main`.

La regla es deliberadamente conservadora: no elimina archivos ni cambia el comportamiento de Mínimo; bloquea futuras incorporaciones accidentales de módulos del videojuego.
