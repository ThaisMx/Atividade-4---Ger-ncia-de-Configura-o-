from flask import Flask, render_template, request, jsonify, session, redirect, url_for
from werkzeug.security import generate_password_hash, check_password_hash
from werkzeug.utils import secure_filename
from datetime import datetime
import json
import os
import uuid
import base64

app = Flask(__name__)
app.secret_key = 'your-secret-key-change-in-production'
app.config['UPLOAD_FOLDER'] = 'static/uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max

# Criar diretório de uploads se não existir
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
os.makedirs('data', exist_ok=True)

# Arquivos de dados (simulando banco de dados)
COUPLES_FILE = 'data/couples.json'
DATES_FILE = 'data/dates.json'
PROGRESS_FILE = 'data/progress.json'

# Inicializar arquivos se não existirem
def init_data_files():
    if not os.path.exists(COUPLES_FILE):
        with open(COUPLES_FILE, 'w') as f:
            json.dump({}, f)

    if not os.path.exists(DATES_FILE):
        dates_data = get_default_dates()
        with open(DATES_FILE, 'w') as f:
            json.dump(dates_data, f, ensure_ascii=False, indent=2)

    if not os.path.exists(PROGRESS_FILE):
        with open(PROGRESS_FILE, 'w') as f:
            json.dump({}, f)

def get_default_dates():
    """100 ideias de dates organizadas por categoria"""
    return [
        # AVENTURA (1-20)
        {"id": 1, "title": "Andar a cavalo", "category": "aventura", "description": "Façam uma aula de equitação ou passeio a cavalo"},
        {"id": 2, "title": "Fazer trilha", "category": "aventura", "description": "Escolham uma trilha e apreciem a natureza juntos"},
        {"id": 3, "title": "Tirolesa", "category": "aventura", "description": "Sintam a adrenalina voando pela tirolesa"},
        {"id": 4, "title": "Caiaque", "category": "aventura", "description": "Remem juntos em um caiaque"},
        {"id": 5, "title": "Escalada indoor", "category": "aventura", "description": "Desafiem-se em uma parede de escalada"},
        {"id": 6, "title": "Paintball", "category": "aventura", "description": "Joguem paintball - mesma equipe ou rivais!"},
        {"id": 7, "title": "Parque de diversões", "category": "aventura", "description": "Voltem a ser crianças em um parque"},
        {"id": 8, "title": "Kart", "category": "aventura", "description": "Compitam em uma corrida de kart"},
        {"id": 9, "title": "Stand-up paddle", "category": "aventura", "description": "Tentem manter o equilíbrio no SUP"},
        {"id": 10, "title": "Arvorismo", "category": "aventura", "description": "Atravessem pontes suspensas nas árvores"},
        {"id": 11, "title": "Mergulho", "category": "aventura", "description": "Explorem o mundo subaquático juntos"},
        {"id": 12, "title": "Rafting", "category": "aventura", "description": "Desçam corredeiras em uma balsa"},
        {"id": 13, "title": "Parapente", "category": "aventura", "description": "Voem juntos (se tiverem coragem!)"},
        {"id": 14, "title": "Canyoning", "category": "aventura", "description": "Desçam cânions explorando cachoeiras"},
        {"id": 15, "title": "Passeio de balão", "category": "aventura", "description": "Vejam o nascer do sol de um balão"},
        {"id": 16, "title": "Surf ou bodyboard", "category": "aventura", "description": "Peguem umas ondas juntos"},
        {"id": 17, "title": "Mountain bike", "category": "aventura", "description": "Façam uma trilha de bike na natureza"},
        {"id": 18, "title": "Rapel", "category": "aventura", "description": "Desçam uma cachoeira ou paredão"},
        {"id": 19, "title": "Voo de helicóptero", "category": "aventura", "description": "Vejam a cidade de cima"},
        {"id": 20, "title": "Acampamento selvagem", "category": "aventura", "description": "Acampem em lugar remoto, só vocês dois"},

        # NATUREZA (21-35)
        {"id": 21, "title": "Piquenique no parque", "category": "natureza", "description": "Preparem uma cesta e relaxem ao ar livre"},
        {"id": 22, "title": "Ver o nascer do sol", "category": "natureza", "description": "Acordem cedo para ver o sol nascer"},
        {"id": 23, "title": "Ver o pôr do sol", "category": "natureza", "description": "Encontrem um lugar especial para o pôr do sol"},
        {"id": 24, "title": "Observar estrelas", "category": "natureza", "description": "Deitem no chão e admirem o céu noturno"},
        {"id": 25, "title": "Visitar jardim botânico", "category": "natureza", "description": "Caminhem entre flores e plantas"},
        {"id": 26, "title": "Fazer um jardim juntos", "category": "natureza", "description": "Plantem flores ou temperos"},
        {"id": 27, "title": "Praia ao amanhecer", "category": "natureza", "description": "Aproveitem a praia vazia de manhã cedo"},
        {"id": 28, "title": "Cachoeira", "category": "natureza", "description": "Encontrem uma cachoeira para explorar"},
        {"id": 29, "title": "Fotografia de natureza", "category": "natureza", "description": "Saiam para fotografar paisagens"},
        {"id": 30, "title": "Colher frutas", "category": "natureza", "description": "Visitem um pomar e colham frutas"},
        {"id": 31, "title": "Caminhar na chuva", "category": "natureza", "description": "Aproveitem um dia chuvoso para caminhar"},
        {"id": 32, "title": "Lago ou lagoa", "category": "natureza", "description": "Passem uma tarde perto da água"},
        {"id": 33, "title": "Observar pássaros", "category": "natureza", "description": "Levem binóculos e identifiquem aves"},
        {"id": 34, "title": "Parque nacional", "category": "natureza", "description": "Visitem um parque nacional"},
        {"id": 35, "title": "Piquenique noturno", "category": "natureza", "description": "Jantem ao ar livre sob as estrelas"},

        # CULTURA (36-50)
        {"id": 36, "title": "Museu", "category": "cultura", "description": "Visitem um museu que nunca foram"},
        {"id": 37, "title": "Teatro", "category": "cultura", "description": "Assistam a uma peça de teatro"},
        {"id": 38, "title": "Show de música ao vivo", "category": "cultura", "description": "Curtam um show juntos"},
        {"id": 39, "title": "Cinema clássico", "category": "cultura", "description": "Assistam a um filme cult ou antigo"},
        {"id": 40, "title": "Livraria", "category": "cultura", "description": "Passem horas em uma livraria, escolham livros um para o outro"},
        {"id": 41, "title": "Feira de artesanato", "category": "cultura", "description": "Explorem uma feira local"},
        {"id": 42, "title": "Galeria de arte", "category": "cultura", "description": "Apreciem arte contemporânea"},
        {"id": 43, "title": "Concerto sinfônico", "category": "cultura", "description": "Ouçam música clássica ao vivo"},
        {"id": 44, "title": "Poetry slam", "category": "cultura", "description": "Assistam a batalhas de poesia"},
        {"id": 45, "title": "Centro histórico", "category": "cultura", "description": "Façam um tour pela parte antiga da cidade"},
        {"id": 46, "title": "Festival cultural", "category": "cultura", "description": "Participem de um festival"},
        {"id": 47, "title": "Stand-up comedy", "category": "cultura", "description": "Riam muito com comédia ao vivo"},
        {"id": 48, "title": "Biblioteca antiga", "category": "cultura", "description": "Visitem uma biblioteca histórica"},
        {"id": 49, "title": "Ópera ou ballet", "category": "cultura", "description": "Vivenciem uma experiência clássica"},
        {"id": 50, "title": "Aula de dança", "category": "cultura", "description": "Aprendam um novo estilo de dança"},

        # EM CASA (51-65)
        {"id": 51, "title": "Cozinhar um prato novo", "category": "casa", "description": "Escolham uma receita desafiadora e cozinhem juntos"},
        {"id": 52, "title": "Noite sem celular", "category": "casa", "description": "Desliguem todos os dispositivos e conversem"},
        {"id": 53, "title": "Maratona de série", "category": "casa", "description": "Assistam uma série inteira juntos"},
        {"id": 54, "title": "Spa em casa", "category": "casa", "description": "Massagens, máscaras faciais, relaxamento total"},
        {"id": 55, "title": "Noite de jogos de tabuleiro", "category": "casa", "description": "Joguem jogos de tabuleiro até tarde"},
        {"id": 56, "title": "Construir algo juntos", "category": "casa", "description": "DIY: montem um móvel ou projeto"},
        {"id": 57, "title": "Karaokê caseiro", "category": "casa", "description": "Cantem suas músicas favoritas"},
        {"id": 58, "title": "Fazer uma pizza do zero", "category": "casa", "description": "Desde a massa até os ingredientes"},
        {"id": 59, "title": "Pintar juntos", "category": "casa", "description": "Tela, tintas e criatividade"},
        {"id": 60, "title": "Ler para o outro", "category": "casa", "description": "Escolham um livro e leiam em voz alta"},
        {"id": 61, "title": "Origami", "category": "casa", "description": "Aprendam a fazer origamis"},
        {"id": 62, "title": "Noite de sobremesas", "category": "casa", "description": "Façam 3 sobremesas diferentes"},
        {"id": 63, "title": "Reorganizar um cômodo", "category": "casa", "description": "Mudem a decoração juntos"},
        {"id": 64, "title": "Videogame cooperativo", "category": "casa", "description": "Joguem um jogo cooperativo"},
        {"id": 65, "title": "Criar playlist juntos", "category": "casa", "description": "Montem a playlist do relacionamento"},

        # DESAFIO (66-80)
        {"id": 66, "title": "24h dizendo SIM", "category": "desafio", "description": "Concordem com tudo que o outro propor (com limites!)"},
        {"id": 67, "title": "Trocar de papéis", "category": "desafio", "description": "Imitem o jeito um do outro o dia todo"},
        {"id": 68, "title": "Falar apenas em inglês", "category": "desafio", "description": "Um dia inteiro em outro idioma"},
        {"id": 69, "title": "Aprender algo novo juntos", "category": "desafio", "description": "Escolham uma habilidade e pratiquem"},
        {"id": 70, "title": "Voluntariado", "category": "desafio", "description": "Ajudem uma causa social juntos"},
        {"id": 71, "title": "Jejum de redes sociais", "category": "desafio", "description": "48h sem Instagram, TikTok, etc"},
        {"id": 72, "title": "Fazer algo que nunca fizeram", "category": "desafio", "description": "Saiam totalmente da zona de conforto"},
        {"id": 73, "title": "Cozinha às cegas", "category": "desafio", "description": "Um venda os olhos, outro guia a receita"},
        {"id": 74, "title": "Dia sem gastar dinheiro", "category": "desafio", "description": "Diversão gratuita o dia inteiro"},
        {"id": 75, "title": "Escrever cartas um para o outro", "category": "desafio", "description": "Cartas manuscritas expressando sentimentos"},
        {"id": 76, "title": "Acordar às 5h", "category": "desafio", "description": "Aproveitem o dia desde cedo"},
        {"id": 77, "title": "Ficar em silêncio por 2h", "category": "desafio", "description": "Comuniquem-se sem palavras"},
        {"id": 78, "title": "Madrugada acordados", "category": "desafio", "description": "Virem a noite conversando e vivenciando"},
        {"id": 79, "title": "Experimentar comida exótica", "category": "desafio", "description": "Restaurante de culinária que nunca provaram"},
        {"id": 80, "title": "Passar o dia sem espelhos", "category": "desafio", "description": "Sem se ver, só se sentindo"},

        # ALEATÓRIO (81-100)
        {"id": 81, "title": "Feirinha de rua", "category": "aleatorio", "description": "Explorem uma feira que nunca foram"},
        {"id": 82, "title": "Dirigir sem destino", "category": "aleatorio", "description": "Peguem o carro e vejam onde param"},
        {"id": 83, "title": "Parque de patinação", "category": "aleatorio", "description": "Andem de patins ou skate juntos"},
        {"id": 84, "title": "Café da manhã na cama", "category": "aleatorio", "description": "Um prepara surpresa para o outro"},
        {"id": 85, "title": "Visitar um brechó", "category": "aleatorio", "description": "Achem tesouros em lojas de segunda mão"},
        {"id": 86, "title": "Aula de culinária", "category": "aleatorio", "description": "Façam um curso profissional"},
        {"id": 87, "title": "Tarde no café", "category": "aleatorio", "description": "Passem horas em um café conversando"},
        {"id": 88, "title": "Visitar um pet shop", "category": "aleatorio", "description": "Brinquem com animais disponíveis"},
        {"id": 89, "title": "Fazer tatuagem juntos", "category": "aleatorio", "description": "Tatuagens combinando (se quiserem!)"},
        {"id": 90, "title": "Sessão de fotos", "category": "aleatorio", "description": "Contratem um fotógrafo ou façam self"},
        {"id": 91, "title": "Boliche", "category": "aleatorio", "description": "Competição amistosa no boliche"},
        {"id": 92, "title": "Sala de fuga (escape room)", "category": "aleatorio", "description": "Resolvam enigmas juntos"},
        {"id": 93, "title": "Massagem profissional", "category": "aleatorio", "description": "Relaxem com massagens a quatro mãos"},
        {"id": 94, "title": "Visitar um aquário", "category": "aleatorio", "description": "Admirem a vida marinha"},
        {"id": 95, "title": "Mercado municipal", "category": "aleatorio", "description": "Provem iguarias locais"},
        {"id": 96, "title": "Tarde de vinhos", "category": "aleatorio", "description": "Degustação de vinhos ou cervejas artesanais"},
        {"id": 97, "title": "Parque aquático", "category": "aleatorio", "description": "Divirtam-se nos toboáguas"},
        {"id": 98, "title": "Mini golf", "category": "aleatorio", "description": "Joguem mini golfe"},
        {"id": 99, "title": "Visitar cidade vizinha", "category": "aleatorio", "description": "Turismo na cidade ao lado"},
        {"id": 100, "title": "Renovar os votos", "category": "aleatorio", "description": "Celebrem o amor de vocês de novo"}
    ]

def load_json(filename):
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            return json.load(f)
    except:
        return {}

def save_json(filename, data):
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

init_data_files()

# Rotas
@app.route('/')
def index():
    if 'couple_id' in session:
        return redirect(url_for('dashboard'))
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        data = request.json
        couple_name = data.get('couple_name')
        partner1_name = data.get('partner1_name')
        partner2_name = data.get('partner2_name')
        password = data.get('password')

        if not all([couple_name, partner1_name, partner2_name, password]):
            return jsonify({'success': False, 'message': 'Todos os campos são obrigatórios'})

        couples = load_json(COUPLES_FILE)

        # Verificar se o casal já existe
        for couple_id, couple_data in couples.items():
            if couple_data['couple_name'].lower() == couple_name.lower():
                return jsonify({'success': False, 'message': 'Nome do casal já existe'})

        # Criar novo casal
        couple_id = str(uuid.uuid4())
        couples[couple_id] = {
            'couple_name': couple_name,
            'partner1_name': partner1_name,
            'partner2_name': partner2_name,
            'password': generate_password_hash(password),
            'created_at': datetime.now().isoformat()
        }
        save_json(COUPLES_FILE, couples)

        # Inicializar progresso
        progress = load_json(PROGRESS_FILE)
        progress[couple_id] = {}
        save_json(PROGRESS_FILE, progress)

        return jsonify({'success': True, 'message': 'Casal registrado com sucesso!'})

    return render_template('register.html')

@app.route('/login', methods=['POST'])
def login():
    data = request.json
    couple_name = data.get('couple_name')
    password = data.get('password')

    couples = load_json(COUPLES_FILE)

    for couple_id, couple_data in couples.items():
        if couple_data['couple_name'].lower() == couple_name.lower():
            if check_password_hash(couple_data['password'], password):
                session['couple_id'] = couple_id
                session['couple_name'] = couple_data['couple_name']
                session['partner1_name'] = couple_data['partner1_name']
                session['partner2_name'] = couple_data['partner2_name']
                return jsonify({'success': True})
            else:
                return jsonify({'success': False, 'message': 'Senha incorreta'})

    return jsonify({'success': False, 'message': 'Casal não encontrado'})

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('index'))

@app.route('/dashboard')
def dashboard():
    if 'couple_id' not in session:
        return redirect(url_for('index'))
    return render_template('dashboard.html')

@app.route('/dates')
def dates_page():
    if 'couple_id' not in session:
        return redirect(url_for('index'))
    return render_template('dates.html')

@app.route('/gallery')
def gallery():
    if 'couple_id' not in session:
        return redirect(url_for('index'))
    return render_template('gallery.html')

@app.route('/random')
def random_date():
    if 'couple_id' not in session:
        return redirect(url_for('index'))
    return render_template('random.html')

# API Endpoints
@app.route('/api/dates')
def get_dates():
    if 'couple_id' not in session:
        return jsonify({'error': 'Não autorizado'}), 401

    dates = load_json(DATES_FILE)
    progress = load_json(PROGRESS_FILE)
    couple_progress = progress.get(session['couple_id'], {})

    # Adicionar informações de progresso aos dates
    for date in dates:
        date_id = str(date['id'])
        if date_id in couple_progress:
            date['completed'] = True
            date['completed_date'] = couple_progress[date_id].get('completed_date')
            date['notes'] = couple_progress[date_id].get('notes', '')
            date['photos'] = couple_progress[date_id].get('photos', [])
        else:
            date['completed'] = False

    return jsonify(dates)

@app.route('/api/dates/<int:date_id>')
def get_date(date_id):
    if 'couple_id' not in session:
        return jsonify({'error': 'Não autorizado'}), 401

    dates = load_json(DATES_FILE)
    progress = load_json(PROGRESS_FILE)
    couple_progress = progress.get(session['couple_id'], {})

    date_obj = next((d for d in dates if d['id'] == date_id), None)
    if not date_obj:
        return jsonify({'error': 'Date não encontrado'}), 404

    date_id_str = str(date_id)
    if date_id_str in couple_progress:
        date_obj['completed'] = True
        date_obj['completed_date'] = couple_progress[date_id_str].get('completed_date')
        date_obj['notes'] = couple_progress[date_id_str].get('notes', '')
        date_obj['photos'] = couple_progress[date_id_str].get('photos', [])
    else:
        date_obj['completed'] = False
        date_obj['notes'] = ''
        date_obj['photos'] = []

    return jsonify(date_obj)

@app.route('/api/dates/<int:date_id>/complete', methods=['POST'])
def complete_date(date_id):
    if 'couple_id' not in session:
        return jsonify({'error': 'Não autorizado'}), 401

    data = request.json
    notes = data.get('notes', '')
    photos = data.get('photos', [])

    progress = load_json(PROGRESS_FILE)
    couple_id = session['couple_id']

    if couple_id not in progress:
        progress[couple_id] = {}

    progress[couple_id][str(date_id)] = {
        'completed_date': datetime.now().isoformat(),
        'notes': notes,
        'photos': photos
    }

    save_json(PROGRESS_FILE, progress)

    return jsonify({'success': True})

@app.route('/api/dates/<int:date_id>/uncomplete', methods=['POST'])
def uncomplete_date(date_id):
    if 'couple_id' not in session:
        return jsonify({'error': 'Não autorizado'}), 401

    progress = load_json(PROGRESS_FILE)
    couple_id = session['couple_id']

    if couple_id in progress and str(date_id) in progress[couple_id]:
        del progress[couple_id][str(date_id)]
        save_json(PROGRESS_FILE, progress)

    return jsonify({'success': True})

@app.route('/api/upload', methods=['POST'])
def upload_photo():
    if 'couple_id' not in session:
        return jsonify({'error': 'Não autorizado'}), 401

    if 'photo' not in request.files:
        return jsonify({'error': 'Nenhuma foto enviada'}), 400

    file = request.files['photo']
    if file.filename == '':
        return jsonify({'error': 'Nenhuma foto selecionada'}), 400

    if file:
        # Gerar nome único
        filename = f"{session['couple_id']}_{uuid.uuid4().hex}_{secure_filename(file.filename)}"
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)

        return jsonify({'success': True, 'filename': filename})

    return jsonify({'error': 'Erro ao fazer upload'}), 500

@app.route('/api/stats')
def get_stats():
    if 'couple_id' not in session:
        return jsonify({'error': 'Não autorizado'}), 401

    dates = load_json(DATES_FILE)
    progress = load_json(PROGRESS_FILE)
    couple_progress = progress.get(session['couple_id'], {})

    total = len(dates)
    completed = len(couple_progress)
    percentage = (completed / total * 100) if total > 0 else 0

    # Estatísticas por categoria
    categories = {}
    for date in dates:
        cat = date['category']
        if cat not in categories:
            categories[cat] = {'total': 0, 'completed': 0}
        categories[cat]['total'] += 1
        if str(date['id']) in couple_progress:
            categories[cat]['completed'] += 1

    return jsonify({
        'total': total,
        'completed': completed,
        'percentage': round(percentage, 1),
        'categories': categories
    })

@app.route('/api/couple-info')
def couple_info():
    if 'couple_id' not in session:
        return jsonify({'error': 'Não autorizado'}), 401

    return jsonify({
        'couple_name': session.get('couple_name'),
        'partner1_name': session.get('partner1_name'),
        'partner2_name': session.get('partner2_name')
    })

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
