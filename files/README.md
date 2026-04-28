# ARIA — Asistente de Respuesta Inteligente Autónomo

> Asistente personal de IA con voz, disponible 24/7. Gestión de tareas, recordatorios y automatización.

![Python](https://img.shields.io/badge/Python-3.11-blue)
![Flask](https://img.shields.io/badge/Flask-3.0-green)
![Claude](https://img.shields.io/badge/Powered%20by-Claude%20AI-purple)

---

## ✨ Características

- 🎤 **Comandos de voz** — habla directo al navegador (Chrome)
- 🔊 **Respuestas por voz** — ARIA te responde hablando
- 📋 **Gestión de tareas** — crea, lista, completa y elimina
- ⏰ **Recordatorios** — programa alertas con fecha y hora
- 🤖 **IA conversacional** — powered by Claude (Anthropic)
- 🌐 **Activo 24/7** — hosteado gratis en Render
- 📱 **Responsive** — funciona en móvil y escritorio

---

## 🚀 Guía de Deploy Paso a Paso

### PASO 1 — Obtener tu API Key de Anthropic

1. Ve a [console.anthropic.com](https://console.anthropic.com)
2. Crea una cuenta gratuita
3. Ve a **API Keys** → **Create Key**
4. Copia la key (empieza con `sk-ant-...`)
5. **Guárdala en un lugar seguro** — solo se muestra una vez

---

### PASO 2 — Subir el código a GitHub

1. Ve a [github.com](https://github.com) e inicia sesión
2. Haz click en **"New repository"** (botón verde)
3. Ponle nombre: `aria-ai-assistant`
4. Déjalo en **Public**
5. Click en **"Create repository"**

Ahora sube los archivos. Tienes dos opciones:

#### Opción A — Desde la web de GitHub (más fácil)
1. En tu repositorio recién creado, haz click en **"uploading an existing file"**
2. Arrastra TODOS los archivos de esta carpeta
3. Haz click en **"Commit changes"**

#### Opción B — Desde terminal (si tienes Git instalado)
```bash
cd ai-assistant
git init
git add .
git commit -m "🚀 ARIA AI Assistant - Initial commit"
git remote add origin https://github.com/TU_USUARIO/aria-ai-assistant.git
git push -u origin main
```

---

### PASO 3 — Deploy gratuito en Render

1. Ve a [render.com](https://render.com)
2. Crea una cuenta gratuita (puedes entrar con GitHub)
3. Click en **"New +"** → **"Web Service"**
4. Selecciona **"Connect a repository"**
5. Autoriza acceso a GitHub y busca `aria-ai-assistant`
6. Haz click en **Connect**

#### Configuración en Render:
| Campo | Valor |
|-------|-------|
| Name | aria-ai-assistant |
| Region | Oregon (US West) |
| Branch | main |
| Runtime | Python 3 |
| Build Command | `pip install -r requirements.txt` |
| Start Command | `gunicorn app:app --bind 0.0.0.0:$PORT` |
| Instance Type | **Free** |

7. Baja hasta **"Environment Variables"**
8. Click **"Add Environment Variable"**
   - Key: `ANTHROPIC_API_KEY`
   - Value: `sk-ant-TU_KEY_AQUI`
9. Click **"Create Web Service"**

⏳ El deploy tarda ~3-5 minutos la primera vez.

---

### PASO 4 — Acceder a ARIA

Render te dará una URL como:
```
https://aria-ai-assistant.onrender.com
```

¡Ábrela en Chrome y ARIA estará disponible las 24 horas!

---

## ⚠️ Importante: Plan Gratuito de Render

El plan gratuito de Render **duerme** el servicio después de 15 minutos sin uso.
Para mantenerlo SIEMPRE activo:

### Opción 1 — UptimeRobot (gratis)
1. Ve a [uptimerobot.com](https://uptimerobot.com)
2. Crea una cuenta gratuita
3. Agrega un monitor HTTP que haga ping cada 5 minutos a tu URL
4. Esto evita que Render duerma el servicio

### Opción 2 — Upgrade a Render Starter ($7/mes)
- Siempre activo sin restricciones

---

## 🛠️ Desarrollo Local

```bash
# 1. Clonar
git clone https://github.com/TU_USUARIO/aria-ai-assistant.git
cd aria-ai-assistant

# 2. Instalar dependencias
pip install -r requirements.txt

# 3. Configurar API key
export ANTHROPIC_API_KEY=sk-ant-tu-key-aqui

# 4. Ejecutar
python app.py

# 5. Abrir en navegador
# http://localhost:5000
```

---

## 💬 Comandos de voz de ejemplo

- *"Crea una tarea para llamar al médico mañana, prioridad alta"*
- *"Lista todas mis tareas pendientes"*
- *"Pon un recordatorio para las 3pm de hoy"*
- *"Marca como completada la tarea número 1"*
- *"¿Qué puedes automatizar por mí?"*
- *"Dame un resumen de mis prioridades del día"*

---

## 📁 Estructura del proyecto

```
aria-ai-assistant/
├── app.py              # Backend Flask + integración Claude
├── templates/
│   └── index.html      # Frontend con voz y UI
├── requirements.txt    # Dependencias Python
├── Procfile           # Configuración para Render/Railway
├── render.yaml        # Deploy automático en Render
├── .github/
│   └── workflows/
│       └── deploy.yml # GitHub Actions CI/CD
├── .gitignore
└── README.md
```

---

## 🔒 Seguridad

- **Nunca** subas tu `ANTHROPIC_API_KEY` al código
- Siempre usa **Variables de Entorno** (como se explica en el Paso 3)
- El `.gitignore` ya excluye archivos `.env`

---

## 📄 Licencia

MIT — Úsalo libremente para proyectos personales.
