# Student Cloud AI Analytics

**Жоба тақырыбы:** «Бұлттық ортада жасанды интеллект көмегімен студенттердің үлгерімін талдау және болжау жүйесі».

Бұл — №13 «Үлкен мәліметтерді автоматты талдау қызметі» тақырыбы бойынша әзірленген оқу жобасы. Жүйе студенттердің оқу көрсеткіштерін талдайды, машиналық оқыту моделі арқылы тәуекел деңгейін болжайды, нәтижелерді визуализациялайды және Google BigQuery бұлттық деректер қоймасына сақтайды.

## Жұмыс істейтін нұсқа

Қолданба Streamlit Community Cloud платформасында орналастырылған:

https://student-cloud-ai-lzme87qscgbuo5xqduld4s.streamlit.app/

## Негізгі мүмкіндіктер

- CSV файлындағы студенттер деректерін пакетпен өңдеу;
- Random Forest машиналық оқыту моделі арқылы тәуекел деңгейін болжау;
- төмен, орташа және жоғары тәуекел топтарын анықтау;
- интерактивті диаграммалар мен негізгі көрсеткіштерді көрсету;
- жеке студент бойынша болжам жасау;
- талдау нәтижесін CSV есебі ретінде жүктеп алу;
- FastAPI арқылы жеке болжам мен топтық JSON есебін алу;
- Google BigQuery-де деректерді сақтау және SQL-сұраныстар арқылы талдау;
- PySpark Structured Streaming көмегімен ағындық деректерді өңдеу;
- Streamlit қолданбасын және PySpark модулін Docker контейнерінде іске қосу.

## Жүйе архитектурасы

```text
CSV деректері ──> Streamlit ──> машиналық оқыту моделі ──> аналитика және CSV есебі
                        │
                        └─────> Google BigQuery ──> бұлттық аналитика

FastAPI ──> машиналық оқыту моделі ──> жеке болжам немесе топтық JSON есебі
PySpark Structured Streaming ──> ағындық деректерді нақты уақыт режимінде өңдеу
```

## Қолданылған технологиялар

- Python 3.12;
- Streamlit;
- pandas және Plotly;
- scikit-learn және Random Forest;
- FastAPI және Uvicorn;
- Google BigQuery;
- Apache Spark / PySpark Structured Streaming;
- Docker;
- GitHub және Streamlit Community Cloud.

## Жобаны жергілікті компьютерде іске қосу

### 1. Виртуалды ортаны құру

Windows PowerShell:

```powershell
py -3.12 -m venv venv312
.\venv312\Scripts\Activate.ps1
pip install -r requirements.txt
```

### 2. Тест деректерін дайындау

```powershell
python generate_data.py
```

### 3. Streamlit қолданбасын іске қосу

```powershell
streamlit run app.py
```

Қолданба браузерде `http://localhost:8501` мекенжайы бойынша ашылады.

## FastAPI сервисін іске қосу

```powershell
python -m uvicorn api:app --reload
```

- API мекенжайы: `http://127.0.0.1:8000`
- Swagger құжаттамасы: `http://127.0.0.1:8000/docs`
- `GET /health` — сервистің жұмыс күйін тексеру.
- `POST /predict` — бір студенттің тәуекел деңгейін болжау.
- `POST /report` — бірнеше студенттің болжамын және тәуекел топтары бойынша жиынтық есепті JSON пішімінде алу.

### Swagger арқылы топтық есеп алу

Swagger бетінде **POST /report → Try it out** тармағын ашыңыз. Сұрау денесіне мына JSON деректерін енгізіп, **Execute** батырмасын басыңыз.

```json
{
  "students": [
    {"attendance": 90, "practice_score": 88, "activity": 85, "missed_tasks": 0},
    {"attendance": 50, "practice_score": 45, "activity": 40, "missed_tasks": 8}
  ]
}
```

`200 OK` жауабында `total_students` өрісі студенттер санын, ал `risk_distribution` өрісі әр тәуекел тобындағы студенттер санын көрсетеді. `predictions` тізімінде әр жазбаның реттік нөмірі (`row_number`), болжанған тәуекел деңгейі (`risk_level`) және модельдің сол санатқа берген ықтималдық бағасы (`confidence`) беріледі. `students` тізімінде кемінде бір жазба болуы керек. Тізім бос болса немесе кіріс деректері тексеруден өтпесе, API `422` кодын қайтарады.

## CSV форматы

Қолданба келесі бағандары бар CSV файлын қабылдайды:

| Баған | Сипаттамасы |
|---|---|
| `student_id` | Студенттің бірегей идентификаторы |
| `attendance` | Сабаққа қатысу көрсеткіші |
| `practice_score` | Практикалық тапсырмалар бағасы |
| `activity` | Студенттің белсенділігі |
| `missed_tasks` | Орындалмаған тапсырмалар саны |
| `final_score` | Қорытынды баға |
| `risk_level` | Нақты тәуекел деңгейі |

> Қазіргі нұсқада CSV бағандарының атаулары кестеде көрсетілген форматқа сәйкес болуы керек.

## Google BigQuery

BigQuery бөлімі талдау нәтижелерін бұлтта сақтауға және жинақталған деректер бойынша аналитика жасауға мүмкіндік береді.

- Google Cloud жобасы: `grounded-datum-406209`;
- деректер жиынтығы: `student_analytics`;
- негізгі кесте: `students`;
- Streamlit беті: `pages/4_BigQuery.py`.

Құпия қызметтік аккаунт кілті `.streamlit/secrets.toml` файлында немесе Streamlit Community Cloud жүйесінің **Secrets** бөлімінде сақталады. Бұл файлды GitHub репозиторийіне жүктеуге болмайды.

Егер жазу режимі `WRITE_TRUNCATE` болса, жаңа жүктеу `students` кестесінің бұрынғы мазмұнын алмастырады. Соңғы жүктелген нұсқа BigQuery бұлтында сақталады.

## PySpark ағындық өңдеу

Ағындық өңдеу модулі PySpark Structured Streaming технологиясын қолданады. Windows жүйесіндегі Hadoop тәуелділіктерімен байланысты мәселелерді болдырмау үшін оны Docker контейнерінде іске қосу ұсынылады.

```powershell
docker build -f Dockerfile.spark -t student-streaming .
docker run --rm --name student-streaming student-streaming
```

Контейнер іске қосылғаннан кейін консольде ағындық пакеттер және есептелген тәуекел деңгейлері көрсетіледі. Жұмысты тоқтату үшін `Ctrl+C` пернелерін басыңыз.

## Streamlit қолданбасын Docker арқылы іске қосу

```powershell
docker build -t student-cloud-ai .
docker run --rm -p 8501:8501 student-cloud-ai
```

Содан кейін `http://localhost:8501` мекенжайын ашыңыз.

## Жоба құрылымы

```text
student-cloud-ai/
├── app.py                  # Streamlit қолданбасы
├── api.py                  # FastAPI сервисі
├── model.py                # Машиналық оқыту моделі
├── generate_data.py        # Тест деректерін құру
├── stream_processing.py    # PySpark ағындық өңдеуі
├── pages/
│   └── 4_BigQuery.py       # BigQuery аналитикасы
├── Dockerfile              # Streamlit контейнері
├── Dockerfile.spark        # PySpark контейнері
├── requirements.txt        # Python кітапханалары
└── README.md
```

## Қауіпсіздік

- Google Cloud қызметтік аккаунтының JSON кілтін GitHub-қа жүктемеңіз;
- `.streamlit/secrets.toml` файлын `.gitignore` тізімінде сақтаңыз;
- құпия кілтті README, код немесе скриншот ішінде жарияламаңыз.

## Жобаның қазіргі күйі

Жобаның негізгі бөліктері іске асырылды және тексерілді:

- Streamlit веб-қолданбасы — дайын;
- машиналық оқыту және CSV талдауы — дайын;
- FastAPI — дайын;
- Google BigQuery интеграциясы — дайын;
- PySpark Structured Streaming — дайын;
- Docker контейнерлері — дайын;
- Streamlit Community Cloud-та орналастыру — дайын.

## Болашақта жақсарту мүмкіндіктері

- әртүрлі атаулары бар CSV бағандарын интерфейсте сәйкестендіру;
- BigQuery кестесіне жүктеу тарихын `WRITE_APPEND` режимінде сақтау;
- пайдаланушыларды тіркеу және авторизациялау;
- модель сапасын қосымша деректермен арттыру;
- автоматты тестілеу және CI/CD үдерісін қосу;
- қазақ тіліндегі толық құжаттама мен қорғау презентациясын дайындау.
