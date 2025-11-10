from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# --------------------------
# Dictionnaire de réponses
# --------------------------
responses = {
    # Conversation générale
    "bonjour": "Bonjour 👋 ! Comment puis-je vous aider aujourd'hui ?",
    "salut": "Salut ! Je suis le chatbot de Neji 😎. Pose-moi une question !",
    "comment ça va": "Je vais super bien, merci ! Et vous ?",
    "aide": "Je peux répondre à vos questions sur Flask, Docker et Azure Cloud.",
    "merci": "Avec plaisir ! 😊",
    "au revoir": "Au revoir 👋 ! À bientôt.",

    # Flask
    "flask": "Flask est un micro-framework Python léger pour créer des applications web facilement.",
    "routes": "Les routes définissent quelles URL correspondent à quelles fonctions dans Flask (@app.route('/')).",
    "templates": "Flask utilise le moteur de templates Jinja2 pour générer du HTML dynamique.",
    "forms": "Les formulaires HTML peuvent être traités avec request.form dans Flask.",
    "debug": "Le mode debug (app.run(debug=True)) permet de voir les erreurs et de recharger automatiquement l'application.",

    # Docker
    "docker": "Docker est une plateforme de conteneurisation qui permet d'exécuter des applications de manière isolée et portable.",
    "image": "Une image Docker contient tout le nécessaire pour exécuter une application (code, dépendances, OS léger).",
    "container": "Un conteneur est une instance en cours d'exécution d'une image Docker.",
    "dockerfile": "Le Dockerfile décrit comment construire une image Docker.",
    "docker build": "La commande 'docker build -t nom_image .' permet de construire une image Docker.",
    "docker run": "La commande 'docker run -p 5000:5000 nom_image' lance un conteneur et mappe les ports.",

    # Azure
    "azure": "Microsoft Azure est une plateforme cloud qui permet de déployer des applications, stocker des données et gérer des services en ligne.",
    "app service": "Azure App Service permet de déployer facilement des applications web conteneurisées ou classiques.",
    "container instances": "Azure Container Instances permet de lancer rapidement des conteneurs sans gérer de serveur.",
    "blob storage": "Azure Blob Storage est un service de stockage pour les fichiers et objets non structurés.",
    "vm": "Azure Virtual Machine permet de créer des serveurs virtuels dans le cloud pour exécuter des applications.",
# Docker enrichi
"docker": "Docker est une plateforme de conteneurisation qui permet d'exécuter des applications de manière isolée et portable. Il est très utile pour le développement, le déploiement et la scalabilité des applications.",
"image": "Une image Docker contient tout le nécessaire pour exécuter une application : le code, les dépendances et un système léger. C'est comme un modèle de conteneur réutilisable.",
"container": "Un conteneur est une instance d'une image Docker en cours d'exécution. Il est isolé, léger et peut être démarré ou arrêté rapidement.",
"dockerfile": "Le Dockerfile est un fichier texte qui décrit comment construire une image Docker étape par étape, avec les dépendances et instructions nécessaires.",
"docker build": "La commande 'docker build -t nom_image .' permet de construire une image Docker à partir d'un Dockerfile.",
"docker run": "La commande 'docker run -p 5000:5000 nom_image' lance un conteneur basé sur une image et mappe les ports pour l'accès externe.",
"docker compose": "Docker Compose permet de définir et de gérer plusieurs conteneurs d'une application via un fichier 'docker-compose.yml'. Très pratique pour les applications multi-services.",
"portabilité": "Docker assure que votre application fonctionne exactement de la même manière sur différents environnements, de votre ordinateur local au cloud.",
"scalabilité": "Avec Docker, il est facile de créer plusieurs instances de votre application pour gérer plus de trafic et assurer la haute disponibilité.",
"isolement": "Chaque conteneur est isolé, ce qui permet d'exécuter plusieurs applications sur le même serveur sans conflits de dépendances.",
"productivité": "Docker accélère le développement et le déploiement grâce à des conteneurs reproductibles et portables."
}

# --------------------------
# Routes Flask
# --------------------------
@app.route('/')
def home():
    return render_template('index.html', name="Neji")

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        message = request.form.get('message')
        print(f"Message reçu de {name} ({email}) : {message}")
        return render_template('contact.html', success=True)
    return render_template('contact.html', success=False)

@app.route('/chat')
def chat():
    return render_template('chat.html')

# --------------------------
# Endpoint chatbot amélioré
# --------------------------
@app.route('/ask', methods=['POST'])
def ask():
    user_message = request.form.get('message', '').lower().strip()
    response = "Désolé, je ne comprends pas encore cette question 😅."

    # Parcours du dictionnaire pour correspondance partielle
    for key, value in responses.items():
        if key in user_message:  # mot-clé partiel
            response = value
            break
    return jsonify({"response": response})

# --------------------------
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
