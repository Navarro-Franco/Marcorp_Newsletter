# Marcorp Newsletter

Portal del grupo: muestra el próximo evento del calendario compartido y tiene una herramienta para dividir cuentas. Es un sitio estático (sin servidor ni base de datos) publicado con GitHub Pages.

## Qué tiene

### Página de eventos (`index.html`)
- **Próximo evento** en grande: hoja de calendario con el día, título, fecha, descripción y cuenta regresiva.
- **Más adelante**: el resto de los eventos, agrupados por mes.
- Si un evento no tiene descripción en Google Calendar, no se muestra nada. Los links de la descripción son clickeables.
- Los eventos de todo el día se leen en UTC para que la fecha no se corra un día.

### Herramientas (`herramientas.html`)
**Dividir una cuenta**: cargás las personas y cuánto puso cada una (0 si no puso nada). La página calcula cuánto le toca a cada uno y quién le transfiere cuánto a quién.

1. Total ÷ personas = lo que le toca a cada uno (el centavo sobrante se reparte entre los primeros).
2. Saldo = lo que puso − lo que le toca. Negativo debe, positivo tiene a favor.
3. Se empareja al que más debe con el que más tiene a favor y se transfiere lo que alcance para dejar a uno en cero. Se repite hasta saldar todo.

Resultado: como máximo n−1 transferencias. No siempre es el mínimo absoluto (eso es un problema difícil y no vale la pena para grupos chicos).

**Link para compartir**: el botón copia una URL con los datos en el `#`, así que no pasan por ningún servidor. Quien abra el link ve la misma división cargada.

Los montos se manejan en centavos enteros para evitar errores de redondeo.

## Cómo se actualizan los eventos

```
Google Calendar (iCal privado) -> GitHub Action -> fetch_events.py -> events.json -> index.html
```

- `fetch_events.py` descarga el `.ics` desde la variable `ICS_URL`, expande eventos recurrentes y escribe en `events.json` los de las próximas 120 días (con 3 horas de margen hacia atrás): título, inicio, fin, si es de todo el día, descripción y ubicación.
- `.github/workflows/update.yml` corre el script **cada 30 minutos**, a mano (`workflow_dispatch`) y cuando cambia el script o el workflow. Si `events.json` cambió, hace commit con el mensaje `update events`.
- Un cambio en el calendario tarda hasta ~30 minutos en la Action, más uno o dos minutos de GitHub Pages. GitHub a veces retrasa los crons.
- La **ubicación no se publica** por defecto, para no exponer direcciones. Para mostrarla, definí `SHOW_LOCATION=1` en el entorno del paso del workflow.

## Archivos

| Archivo | Para qué sirve |
|---|---|
| `index.html` | Página de eventos |
| `herramientas.html` | Divisor de cuentas |
| `style.css` | Estilos compartidos (paleta Everforest dark hard) |
| `fetch_events.py` | Convierte el iCal en `events.json` |
| `events.json` | Datos de los eventos (lo escribe la Action, no editar a mano) |
| `.github/workflows/update.yml` | Automatización que actualiza los eventos |

## Configuración inicial

1. En el repo: **Settings -> Secrets and variables -> Actions**, crear el secreto `ICS_URL` con la dirección iCal secreta del calendario (Google Calendar -> Configuración del calendario -> *Dirección secreta en formato iCal*). Quien tenga esa URL puede ver el calendario, así que no la publiques.
2. **Settings -> Pages**: publicar desde la rama `main`.
3. Correr la Action una vez a mano desde la pestaña Actions.

## Probar en local

```bash
ICS_URL=/ruta/a/calendario.ics python fetch_events.py   # requiere: pip install icalendar recurring-ical-events
python -m http.server 8000                               # abrir http://localhost:8000
```

## Diseño

Paleta [Everforest](https://github.com/sainnhe/everforest) dark hard. Sin dependencias externas ni fuentes web: solo tipografías del sistema.
