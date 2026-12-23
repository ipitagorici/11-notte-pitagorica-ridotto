# Manimations Repository Template

Questa repository è pensata per definire una struttura comune a tutto il codice sorgente e relativi exports che vengono utilizzati per creare il materiale utilizzato nelle presentazioni delle varie rassegne.

La struttura intende seguire delle semplici regole di buonsenso per dare una buona organizzazione al codice e agli asset, per impedire alla vena creativa che accompagna la fase di creazione delle animazioni di prendere il sopravvento sullo spirito preciso e ordinato dell'informatico.

## Struttura di lavoro: ManimProjects
Questa repository **non** contiene né un ambiente virtuale né i propri `assets`: vive dentro la cartella condivisa `ManimProjects/`, che contiene l'unico ambiente Python (`.venv`), le dipendenze, gli `assets/` e `custom-mobjects/`, e al suo interno tutte le repository delle animazioni:

```
ManimProjects/
├── .venv/                  # unico ambiente per tutte le repo
├── pyproject.toml          # dipendenze condivise (manim, ...)
├── .python-version         # versione di Python condivisa
├── assets/                 # imgs/, fonts/, videos/ condivisi
├── custom-mobjects/        # oggetti Manim riutilizzabili
├── <repo-serata-1>/        # questa repo (da template)
└── <repo-serata-2>/
```

La cartella viene gestita con il tool da riga di comando [`manimpm`](https://github.com/ipitagorici/mpm).

> [!WARNING]
> Non aggiungere `pyproject.toml`, `uv.lock` o `.python-version` dentro questa repo: `uv run` userebbe un ambiente separato invece di quello condiviso. Per aggiungere pacchetti usa `manimpm add <pacchetto>`.

## Come compilare un'animazione
### Prerequisiti software
1. Questo progetto utilizza `uv` (doc. ufficiale: https://docs.astral.sh/uv/) come project manager di Python, `git` e la GitHub CLI `gh` (https://cli.github.com, poi `gh auth login`).
    - installa `uv` guardando la documentazione ufficiale oppure tramite il seguente comando:

```sh
curl -LsSf https://astral.sh/uv/install.sh | sh
```

    - installa `manimpm` (richiede Rust):

```sh
cargo install --git https://github.com/ipitagorici/mpm
```

2. Crea la cartella `ManimProjects` (con ambiente, `manim`, assets e custom-mobjects) e clona questa repo al suo interno:
```sh
manimpm init
cd ManimProjects
manimpm clone <creator> <repo>      # oppure: manimpm clone <link>
```
    - `manimpm new <nome>` crea una nuova repo da questo template dentro `ManimProjects` (con `--github <owner>` la crea anche su GitHub); `manimpm fix [repo]` adegua una repo esistente a questa struttura (prima prova con `--dry-run`).
    - altri comandi utili: `manimpm add <pacchetto>`, `manimpm remove <pacchetto>`, `manimpm python <versione>`, `manimpm upgrade`, `manimpm sync`.

3. Assicurati di aver installato le dipendenze necessarie a `manim` per poter funzionare correttamente (i.e. su MacOS. `cairo`, `pkg-config`, consulta la [documentazione](https://docs.manim.community/en/stable/installation/uv.html) per le istruzioni di installazione personalizzate per il tuo OS.)

> [!IMPORTANT] 
> **Versione Python** — Versione di Python richiesta: 3.13 (vedasi il file `.python-version` nella root di `ManimProjects`; si cambia con `manimpm python <versione>`)
    
> [!IMPORTANT]
> **LaTex** — Anche se la guida ufficiale di Manim segnala LaTex come dipendenza opzionale per Manim, è caldamente consigliato installarlo in qualsiasi caso (altrimenti oggetti come `Tex` o `MathTex` non sono utilizzabili).
> - `manimpm doctor` verifica cosa manca e `manimpm doctor --fix` installa LaTeX (MiKTeX su Windows, MacTeX su macOS, TeX Live su Linux).
> - Ricorda: riavvia il terminale (o il sistema) una volta installato tutto quanto!

4. Una volta fatto, è possibile lanciare il seguente comando per verificare la correttezza delle installazioni effettuate:
```sh
uv run manim checkhealth
```

Verrà mostrato nel terminale un risultato del genere:
```sh
Checking whether your installation of Manim Community is healthy...
- Checking whether manim is on your PATH ... PASSED
- Checking whether the executable belongs to manim ... PASSED
- Checking whether latex is available ... PASSED
- Checking whether dvisvgm is available ... PASSED
```
- assicurarsi di avere tutte le voci spuntate con `PASSED`!

### Da linea di comando
Aprendo un terminale nella root di questa repo (dentro `ManimProjects/`), è possibile digitare
```sh
uv run manim -pqm TestScene.py
```

Per semplificare la compilazione è possibile utilizzare il wrapper di Manim `manimw.py`, presente all'interno della root del progetto.

Le opzioni da riga di comando che il wrapper accetta sono visualizzabili digitando: 
```sh
uv run ./manimw.py -h
```
che produrrà un output simile:
```sh
usage: manimw.py [-h] [-a] [-r {16:9,16:10}] [-q {l,m,h}] [-m] [file] [scene]

positional arguments:
  file                  Path to the manim .py file
  scene                 Specific Scene class

options:
  -h, --help            show this help message and exit
  -a, --all             Compile everything in src/
  -r, --ratio {16:9,16:10}
  -q, --quality {l,m,h}
                        Choose the quality of the rendering — l: low, m: medium,
                        h: high
  -m, --media           Choose to keep media/ folder (default: False)
```

Ricorda di precedere **sempre** l'esecuzione dello script da `uv run`; i.e.:
```sh
uv run manimw.py -a -r 16:10
```

Alcune note sullo script `manimw.py`:
1. capisce autonomamente se la manimazione produce un video oppure un'immagine
2. capisce autonomamente, qualora si trattasse di un video, se è diviso in sezioni (i.e. se viene fatto utilizzo di `self.next_section()` all'interno dello script)
3. riesce a renderizzare più scene contenute in un unico file
4. replica la struttura di cartelle di `src` in una nuova cartella `exports`

## Struttura
Alcune indicazioni generali:
- tutti i file sorgente delle animazioni dovrebbero essere memorizzati nella cartella `src/`, la cui organizzazione interna varia a seconda della scaletta della serata:
  - se la serata prevede più relazioni, è bene creare una cartella per relazione il cui nome include anche l'ordine di quest'ultima all'interno della scaletta (ad esempio, `04-Archita` se l'intervento su Archita è al quarto posto tra gli interventi in scaletta);
  - ogni sottocartella riprende il numero della cartella padre + il numero della sottoparte (i.e. `04-Archita/04-01-Storia/`)
- immagini o altri file utilizzati all'interno delle animazioni vanno salvati nella cartella condivisa `ManimProjects/assets/` (un livello sopra questa repo). Il file `manim.cfg` imposta `assets_dir = ../assets`, quindi nel codice si usano percorsi relativi ad essa (i.e. `ImageMobject("imgs/logo.png")`, non `assets/imgs/logo.png`);
- naming convention per i file:
  - usare il PascalCase per i file (i.e. `NomeMoltoLungo.py`),
  - quando si rende necessario inserire un numero, possibilmente precederlo da uno `0` se si tratta di una singola cifra (ad esempio: `9 => 09`);
