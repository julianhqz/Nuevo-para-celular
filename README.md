# Gusanito Saber Pro Biofísica - Evaluación 20 preguntas + PDF

## Cambios de esta versión

- 20 preguntas fijas, sin opción de cambiar el número.
- 15 segundos iniciales de lectura por pregunta.
- Velocidad lenta fija del gusanito.
- Controles con flechas del computador y W-A-S-D.
- Botones táctiles sensibles para celular/tablet.
- Botón final para generar informe en PDF con calificación y retroalimentación por pregunta.

## Ejecutar localmente

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Subir a Streamlit Cloud

Sube o reemplaza estos archivos en GitHub:

- `app.py`
- `questions.json`
- `requirements.txt`
- `runtime.txt`
- `README.md`

Luego entra a Streamlit Cloud y usa:

`Manage app > Reboot app`


## Nuevo control de intentos

- Al finalizar un intento aparece el botón **Nuevo intento**.
- La aplicación conserva en el navegador la **calificación más alta** mediante `localStorage`.
- El informe PDF se genera con el **mejor intento registrado**.
- Después de generar el PDF, la evaluación queda cerrada en ese navegador y se oculta el botón de nuevo intento.


## Controles de integridad añadidos

Esta versión incluye:

- Bloqueo de selección de texto.
- Bloqueo de clic derecho.
- Bloqueo de copiar, cortar y pegar.
- Bloqueo de atajos comunes: Ctrl/Cmd + C, V, X, A, S, P, U, I, J.
- Registro de intentos de acción bloqueada.
- Penalización automática de la pregunta actual si el estudiante cambia de pestaña, cambia de ventana, minimiza, cierra o la página pierde foco.
- Los eventos de integridad quedan registrados en la tabla final y en el PDF.

Nota: ninguna app web puede impedir al 100% una captura de pantalla externa o con otro dispositivo. Esta versión aumenta el control y deja trazabilidad de eventos dentro del navegador.


## Ajuste de inicio por movimiento

- La pregunta aparece primero y el gusanito permanece quieto.
- Desde que la pregunta aparece, el control de integridad queda activo.
- Si el estudiante sale de la pestaña antes o durante la pregunta, esa pregunta queda en cero.
- El gusanito y el temporizador de respuesta empiezan inmediatamente cuando el estudiante presiona una flecha, W-A-S-D o un botón táctil.


## Ajustes de esta versión

- Las respuestas correctas fueron redistribuidas: {'A': 5, 'B': 5, 'C': 5, 'D': 5}.
- Se agregó botón de pantalla completa.
- Se compactó la interfaz móvil para reducir desplazamiento.
- El tablero y los controles táctiles se adaptan mejor al ancho del celular.
- Las opciones se mantienen en dos columnas en celular para ahorrar espacio.
