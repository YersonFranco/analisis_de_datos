# Análisis de Datos · Riwi

Portafolio académico organizado por semanas. El sitio presenta las cuatro etapas del módulo y reserva una página para documentar aprendizajes, procesos y evidencias de cada semana.

## Estructura

- `index.html`: portada con las cuatro semanas.
- `css/style.css`: estilos compartidos y diseño adaptable.
- `img/`: recursos visuales del sitio.
- `semana-1/` a `semana-4/`: páginas de cada semana y su carpeta `entregable/`.
- `semana-1/entregable/`: copia Excel de la base Riwi Asistencia.
- [Base de datos en Google Sheets](https://docs.google.com/spreadsheets/d/1yX_kceDwP6PKxuiJWuJ2Aaksjwln8z6Zbtt2-NbqlN8/edit?usp=sharing).
- `semana-2/entregable/`: PDF actualizado, PDF original y vista interactiva local.
- Las carpetas `entregable/` de las semanas 3 y 4 quedan preparadas para sus archivos.

Abre `index.html` en un navegador para recorrer el sitio.

## Entrega del módulo

Los dos productos formales son la base en Google Sheets y el dashboard Riwi Asistencia. Los datos son ficticios.

1. [Base en Google Sheets](https://docs.google.com/spreadsheets/d/1yX_kceDwP6PKxuiJWuJ2Aaksjwln8z6Zbtt2-NbqlN8/edit?usp=sharing)
2. [Resumen actualizado de dos páginas en PDF](semana-2/entregable/Riwi_Asistencia_Dashboard_Resumen.pdf)

El resumen PDF y la [vista interactiva local](semana-2/entregable/Riwi_Asistencia_dashboard.html) se calculan desde la copia Excel. Incluyen cuatro indicadores, tendencia semanal, comparaciones por clan y día, seguimiento y una pregunta propia. La vista HTML permite filtrar y comparar intervalos cuando hay datos anteriores. El PDF es estático.

Se conserva el [PDF original recibido](semana-2/entregable/Riwi_Asistencia_Dashboard_Looker_Van_Rossum.pdf). No se verificó que los PDF procedan de una exportación de Looker Studio. Para entregar una exportación nativa, abre el informe desde la cuenta propietaria y usa Archivo → Descargar → PDF.

El PDF actualizado se reproduce con `python scripts/generar_dashboard_asistencia.py` desde la raíz, con `openpyxl` y `reportlab` instalados.

La guía de Riwi admite el enlace, PDF o archivo adjunto para cada entrega. Si se entrega el enlace de un servicio, el TL debe poder abrirlo como lector. El enlace de Sheets se abrió en modo «Solo ver» durante la revisión. No se verificó el acceso con la cuenta del TL ni se obtuvo un enlace al informe editable de Looker Studio.

### Preguntas del proyecto

- ¿Qué clan concentra más llegadas tarde? Nakamoto, con 14 de 53.
- ¿Qué día tiene menor asistencia? Los viernes, con 73,3 %.
- ¿Qué coders requieren seguimiento por tres o más ausencias? Son 7; C022 acumula 8 y C008 acumula 5.

Las cifras corresponden a los 360 registros de la copia local. La base utiliza 7 clanes, mientras la guía propone 3 para la simulación. Se conservaron los 7 para mantener la correspondencia con el dashboard entregado.

### Verificación antes de subir a Moodle

- Confirmar que el TL puede abrir la hoja y el PDF.
- Confirmar desde la cuenta propietaria que «Registro de asistencia» sigue vinculado y que llegan nuevas respuestas a Sheets.
- Si se prefiere entregar Looker Studio mediante enlace, compartir el informe con el TL como lector y añadir su URL a la página de la semana 2.
- Revisar en Looker Studio la comparación con el periodo anterior, los filtros cruzados y la tabla de detalle. El PDF es estático y no permite comprobar estas opciones.
