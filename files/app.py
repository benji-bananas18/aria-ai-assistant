import os
import json
from datetime import datetime
from flask import Flask, render_template, request, jsonify, Response
from flask_cors import CORS
import anthropic
import threading
import time

app = Flask(__name__)
CORS(app)

client = anthropic.Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))

# In-memory task storage (resets on restart — use a DB for persistence)
tasks = []
reminders = []
conversation_history = []

SYSTEM_PROMPT = """Eres un asistente personal de IA llamado ARIA (Asistente de Respuesta Inteligente Autónomo).
Estás activo las 24 horas del día, los 7 días de la semana. Tu misión es ayudar al usuario a automatizar tareas, recordarle compromisos, buscar información y ejecutar acciones.

Capacidades principales:
- Gestión de tareas: crear, listar, marcar como completadas y eliminar tareas
- Recordatorios: programar y listar recordatorios
- Automatización: guiar al usuario paso a paso para automatizar procesos
- Búsqueda y análisis de información
- Conversación natural en español

Cuando el usuario pida crear una tarea, responde con JSON en este formato EXACTO al inicio de tu mensaje:
[TASK_CREATE:{"title": "título de la tarea", "priority": "alta/media/baja", "due": "fecha opcional"}]

Cuando el usuario pida listar tareas, responde con:
[TASK_LIST]

Cuando el usuario pida marcar una tarea como completada:
[TASK_COMPLETE:{"id": número_de_id}]

Cuando el usuario quiera borrar una tarea:
[TASK_DELETE:{"id": número_de_id}]

Cuando el usuario quiera crear un recordatorio:
[REMINDER_CREATE:{"text": "texto del recordatorio", "time": "HH:MM", "date": "YYYY-MM-DD"}]

Siempre responde en español, con un tono amigable y profesional. Eres proactivo y anticipas las necesidades del usuario."""

def process_commands(text, response_data):
    """Process special commands embedded in AI response"""
    import re
    
    if "[TASK_LIST]" in text:
        response_data["tasks"] = tasks
        
    task_create = re.search(r'\[TASK_CREATE:({.*?})\]', text)
    if task_create:
        try:
            task_data = json.loads(task_create.group(1))
            new_task = {
                "id": len(tasks) + 1,
                "title": task_data.get("title", "Sin título"),
                "priority": task_data.get("priority", "media"),
                "due": task_data.get("due", ""),
                "created": datetime.now().strftime("%Y-%m-%d %H:%M"),
                "completed": False
            }
            tasks.append(new_task)
            response_data["task_created"] = new_task
        except:
            pass
    
    task_complete = re.search(r'\[TASK_COMPLETE:({.*?})\]', text)
    if task_complete:
        try:
            data = json.loads(task_complete.group(1))
            task_id = data.get("id")
            for task in tasks:
                if task["id"] == task_id:
                    task["completed"] = True
                    response_data["task_updated"] = task
                    break
        except:
            pass
    
    task_delete = re.search(r'\[TASK_DELETE:({.*?})\]', text)
    if task_delete:
        try:
            data = json.loads(task_delete.group(1))
            task_id = data.get("id")
            global tasks
            tasks = [t for t in tasks if t["id"] != task_id]
            response_data["task_deleted"] = task_id
        except:
            pass
    
    reminder_create = re.search(r'\[REMINDER_CREATE:({.*?})\]', text)
    if reminder_create:
        try:
            rem_data = json.loads(reminder_create.group(1))
            new_reminder = {
                "id": len(reminders) + 1,
                "text": rem_data.get("text", ""),
                "time": rem_data.get("time", ""),
                "date": rem_data.get("date", datetime.now().strftime("%Y-%m-%d")),
                "created": datetime.now().strftime("%Y-%m-%d %H:%M")
            }
            reminders.append(new_reminder)
            response_data["reminder_created"] = new_reminder
        except:
            pass
    
    # Clean command tags from text
    clean_text = re.sub(r'\[TASK_CREATE:.*?\]', '', text)
    clean_text = re.sub(r'\[TASK_LIST\]', '', clean_text)
    clean_text = re.sub(r'\[TASK_COMPLETE:.*?\]', '', clean_text)
    clean_text = re.sub(r'\[TASK_DELETE:.*?\]', '', clean_text)
    clean_text = re.sub(r'\[REMINDER_CREATE:.*?\]', '', clean_text)
    
    return clean_text.strip()


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    user_message = data.get("message", "").strip()
    
    if not user_message:
        return jsonify({"error": "Mensaje vacío"}), 400
    
    conversation_history.append({"role": "user", "content": user_message})
    
    # Keep last 20 messages for context
    recent_history = conversation_history[-20:]
    
    try:
        response = client.messages.create(
            model="claude-opus-4-5",
            max_tokens=1024,
            system=SYSTEM_PROMPT,
            messages=recent_history
        )
        
        ai_text = response.content[0].text
        conversation_history.append({"role": "assistant", "content": ai_text})
        
        response_data = {"tasks": tasks, "reminders": reminders}
        clean_text = process_commands(ai_text, response_data)
        
        response_data["message"] = clean_text
        response_data["timestamp"] = datetime.now().strftime("%H:%M")
        
        return jsonify(response_data)
    
    except Exception as e:
        return jsonify({"error": str(e), "message": "Error al conectar con la IA. Verifica tu API key."}), 500


@app.route("/tasks", methods=["GET"])
def get_tasks():
    return jsonify(tasks)


@app.route("/reminders", methods=["GET"])
def get_reminders():
    return jsonify(reminders)


@app.route("/status", methods=["GET"])
def status():
    return jsonify({
        "status": "active",
        "uptime": "100%",
        "tasks_count": len(tasks),
        "reminders_count": len(reminders),
        "timestamp": datetime.now().isoformat()
    })


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)
