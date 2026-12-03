# FallGuard AI Pro 3.0 — Streamlit Community Cloud

Prototipo demostrativo de detección visual de posibles caídas. No es un dispositivo médico validado ni sustituye la supervisión humana.

## Despliegue
1. Descomprimir el ZIP y subir todos los archivos y carpetas a la raíz de un repositorio GitHub (incluida `.streamlit`). No subir solamente el ZIP.
2. En https://share.streamlit.io/ seleccionar Create app, elegir repositorio y rama (por ejemplo main) y establecer Main file path: `app.py`.
3. En Advanced settings seleccionar Python 3.11 o 3.12. Pulsar Deploy.
4. Abrir la URL HTTPS directamente en Chrome, Edge o Safari y conceder permiso de cámara. En móviles, evitar navegadores integrados de WhatsApp u otras aplicaciones.

## Ejecución local
```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

## Arquitectura
Streamlit aloja el componente HTML/JS original. MediaPipe Tasks Vision 0.10.21 descarga el modelo Pose Landmarker Full desde el CDN original, con GPU y alternativa CPU. El video y los fotogramas se procesan localmente en el navegador; no se envían al servidor Streamlit. Se requiere internet para el modelo. No se necesitan OpenCV, PyTorch, Node ni paquetes del sistema para desplegar.

## Alcance y pruebas
Se conserva el algoritmo de detección, la interfaz, las alertas locales, la exportación CSV y las referencias de cama/suelo. El componente comunica su altura a Streamlit para adaptarse a móviles. El correo SMTP está deshabilitado explícitamente: el HTML original dependía de un server.py y endpoints /api/status y /api/alert que no se proporcionaron. No se almacenan eventos en servidor; exportar antes de recargar la página. La cámara depende de permisos y compatibilidad del navegador. Usar únicamente videos autorizados, preferiblemente simulados, sin pacientes identificables. Se comprobó sintaxis de Python y JavaScript, no se realizó despliegue real ni prueba de cámara/modelo en navegador.
