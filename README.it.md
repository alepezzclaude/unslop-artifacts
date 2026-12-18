# unslop-artifacts

*Read in English: [README.md](README.md)*

Una skill per agenti AI che producono **output presentabili che mostrano e spiegano**: pagine HTML e artifact, documenti e report, presentazioni, infografiche e caroselli, anteprime e canvas nelle chat. Ogni concetto importante ha una forma visiva *e*, accanto, una spiegazione scritta per intero, pensata per chi non ha seguito la conversazione da cui nasce il lavoro.

Funziona in **italiano e in inglese** e segue il formato aperto [Agent Skills](https://agentskills.io): la leggono Claude Code, claude.ai, Codex, ChatGPT, GitHub Copilot, Gemini CLI, Antigravity, Cursor e gli altri agenti che supportano le skill. Si installa anche come plugin di Claude Code.

## Perché

Le presentazioni, i report e le pagine fatti da un agente sbagliano in due modi opposti. Alcuni sono muri di testo, altri sono decorazione che nessuno sa interpretare. Lasciano passare la cucina della sessione («come detto», «opzione B», «v3»), usano le formule che ormai si riconoscono come generate («non è X, è Y», il ritmo ternario, le lineette dappertutto), scrivono come certe cose dedotte e somigliano a tutti gli altri output fatti con l'AI. Questa skill dà all'agente una procedura che produce altro: un lavoro che chi non ha seguito il progetto può leggere e capire, dal telefono, in riunione o su carta.

## Italiano e inglese

Il testo generato si tradisce in modo diverso in ogni lingua. In inglese esistono molte guide e skill che insegnano agli agenti a evitare «delve», «it's not X, it's Y» e le lineette ovunque; in italiano quasi nessuna. E l'italiano scritto da un modello ha segnali tutti suoi: i calchi dall'inglese («giocare un ruolo chiave», «andiamo a vedere», «fare senso»), le aperture e le chiusure da manuale («In un mondo in cui...», «In sintesi»), il burocratese, i titoli con la maiuscola a ogni parola, le lineette che l'italiano usa pochissimo, gli accenti sbagliati.

La skill li gestisce entrambi in un unico posto. La procedura, il contratto della sezione e le regole di impaginazione valgono in ogni lingua; le regole di scrittura sono in due versioni: `references/writing.md` per l'inglese e `references/writing-it.md`, scritta in italiano, per l'italiano. Il controllo riconosce la lingua del testo e applica le regole giuste.

## Cosa fa l'agente con la skill

- Scrive una **scheda del lettore** e un **inventario dei fatti** prima di tutto il resto: così l'output spiega quello che il lettore non sa, e le cose dedotte diventano domande invece di affermazioni inventate.
- **Sceglie il mezzo** in base all'uso (pagina, documento, presentazione, infografica, anteprima in chat) e rifà l'impaginazione quando lo stesso contenuto va in più mezzi.
- Imposta l'output come un **argomento**: titoli che dicono la conclusione, una figura per sezione o per slide, la spiegazione di ogni figura, i dettagli su richiesta.
- Mostra **la cosa vera** (la mail e la bozza che ne nasce, il preventivo, il messaggio), ricostruita nel mezzo scelto.
- Sceglie la forma visiva dal concetto: flowchart disegnati che sul telefono si ridispongono in verticale, grafici a unità, prima e dopo sulla stessa figura, simulatori «e se...?» nelle pagine e tabelle di scenari nei mezzi statici, grafici nativi modificabili nei documenti e nelle presentazioni.
- In HTML aggiunge movimento e interazione solo dove servono, con **dodici ricette provate** (visita guidata, un punto che percorre il flusso, scrollytelling che non si inceppa tornando indietro, contatori, «?» sui passi, p5.js, shader, three.js), curve da animatore e una **modalità «Present»** provata che trasforma la pagina in slide con le note per chi presenta.
- Applica il **brand** del destinatario o una direzione presa dal soggetto, ed evita i look da AI del momento.
- Esegue i **controlli**: un controllo dei testi per HTML, Word, PowerPoint e Markdown (formule da AI e calchi in italiano e in inglese con riconoscimento automatico della lingua, gergo della sessione, lineette, titoli-etichetta, sezioni o slide senza figura, slide senza note), e gli screenshot delle pagine HTML su desktop e telefono, in tema chiaro e scuro.

## Risultati

Due richieste realistiche, fatte da un agente nuovo senza e con la skill (dettagli e metodo in [`evals/`](evals/)). Le prime misure sono state fatte con la prima versione della skill, in italiano e su pagine HTML; questa versione ha le stesse regole.

| | Senza la skill | Con la skill |
|---|---|---|
| Testo esplicativo | 366 e 611 parole | 1.331 e 1.156 parole |
| Figure | 2 e 2 | 7 e 6 |
| Interazione | nessuna | da 9 a 28 controlli: visite guidate, «?» sui passi, simulatori, modalità presentazione |
| La cosa vera (mail e bozza, preventivo) | no | sì |
| Fatti dedotti | scritti come certi in una pagina | elencati come domande per l'utente |

## Installazione

I percorsi vengono dalla documentazione di ciascun prodotto, consultata il 18/12/2026. Finora è stata provata da capo a fondo solo l'installazione come plugin di Claude Code.

| Agente | Come |
|---|---|
| **Claude Code** | Come plugin: `/plugin marketplace add alepezzclaude/unslop-artifacts`, poi `/plugin install unslop-artifacts@unslop-artifacts` (si richiama con `/unslop-artifacts:unslop-artifacts`). Oppure copia `skills/unslop-artifacts` in `~/.claude/skills/` |
| **claude.ai e app di Claude** | Customize, Skills, Add, Upload skill: uno ZIP con la cartella `unslop-artifacts` al primo livello. Oppure Plugins, Add marketplace, `alepezzclaude/unslop-artifacts`. Serve l'esecuzione del codice attiva |
| **Codex** (CLI, IDE, app desktop di ChatGPT) | `$skill-installer install https://github.com/alepezzclaude/unslop-artifacts/tree/main/skills/unslop-artifacts`, oppure `codex plugin marketplace add alepezzclaude/unslop-artifacts`, oppure copia la cartella in `~/.agents/skills/` |
| **ChatGPT** (web) | Plugins, Skills, Add, Upload from your computer (lo stesso ZIP). Le skill personali sono documentate per i piani Business, Enterprise, Healthcare ed Edu. Nella chat normale gli script non girano; le regole valgono lo stesso |
| **GitHub Copilot** (CLI, VS Code) | `gh skill install alepezzclaude/unslop-artifacts unslop-artifacts`, oppure copia la cartella in `~/.copilot/skills/` o `~/.agents/skills/` |
| **Gemini CLI** | `gemini skills install https://github.com/alepezzclaude/unslop-artifacts --path skills/unslop-artifacts` |
| **App Gemini** | Pagina Skills, carica lo ZIP (dal web o dall'app per Mac). Se il caricamento rifiuta lo script `.mjs`, carica la cartella senza `scripts/` |
| **Antigravity, Cursor, Amp, OpenCode, goose, Devin e altri** | Copia la cartella in `~/.agents/skills/` (utente) o `.agents/skills/` (progetto), la cartella che legge la maggior parte degli agenti. Antigravity accetta anche `agy plugin install https://github.com/alepezzclaude/unslop-artifacts` |
| **Qualsiasi agente, con la CLI delle skill** | `npx skills add alepezzclaude/unslop-artifacts -g` ([skills.sh](https://skills.sh); riconosce da sola gli agenti installati) |

Per creare lo ZIP da caricare nelle app:

```bash
git clone https://github.com/alepezzclaude/unslop-artifacts.git
cd unslop-artifacts/skills && zip -r ../unslop-artifacts.zip unslop-artifacts
```

Dopo l'installazione basta chiedere l'output («fammi una pagina che spieghi questa automazione al cliente», «trasforma questi appunti in una presentazione per la call di giovedì»): l'agente carica la skill quando la richiesta corrisponde alla sua descrizione.

## Cosa fanno gli script

Gli script sono facoltativi: la skill funziona anche senza. Girano solo sul tuo computer.

- `scripts/check.py` (Python 3, solo libreria standard) legge il file che gli passi (`.html`, `.docx`, `.pptx`, `.md`, `.txt`) e stampa un resoconto. Non scrive file e non usa la rete.
- `scripts/screenshot.mjs` (Node 22 o successivo, senza dipendenze) copia la pagina HTML in una cartella temporanea, avvia in locale un Chrome o Chromium senza interfaccia con il debug remoto su una porta casuale di localhost, fa gli screenshot e li salva, insieme al testo visibile della pagina, nella cartella che scegli. La pagina può caricare i font e le librerie che usa dai CDN pubblici. Nient'altro viene inviato altrove. Con `--chrome=<percorso>` scegli il browser. Non legge variabili d'ambiente.
- Per vedere documenti e presentazioni come immagini servono LibreOffice e `pdftoppm`, se li hai (`references/formats.md`, sezione 7).

## Requisiti

- Per le sole regole: niente.
- Per i controlli: Python 3; per gli screenshot delle pagine HTML, Node 22 o successivo e Chrome o Chromium; per le anteprime di documenti e presentazioni, LibreOffice e poppler-utils.
- Gli strumenti di formato che l'agente ha già vengono usati quando ci sono: per gli artifact di Claude le skill integrate `artifact-design`, `dataviz` e `artifact-diagramming`, per i file Office le skill o le librerie `docx` e `pptx`. Senza, la skill usa le sue note (`references/page-contract.md`, `references/formats.md`).

## Adattarla a te

- **Brand.** Copia `references/brands/_template.md` in `references/brands/<tuo-brand>.md` e compilalo dalle fonti del brand. La skill lo usa quando un output va a quel cliente o presenta il tuo lavoro.
- **Regole di casa.** Aggiungi le tue correzioni in `SKILL.md` («What never goes in») o in `references/writing-it.md`. L'ordine di precedenza in `SKILL.md` dice quale regola vince quando due si contraddicono.

## Struttura

```
.claude-plugin/          manifest del plugin e del marketplace (Claude Code, claude.ai, app desktop di ChatGPT, CLI delle skill)
skills/unslop-artifacts/
  SKILL.md               procedura, contratto della sezione, budget, cosa non entra mai
  agents/openai.yaml     nome e prompt predefinito per Codex e ChatGPT
  references/            formati, contratto della pagina, scrittura (inglese) e writing-it (italiano), forme visive,
                         movimento e interazione, presentazioni, brand e direzione, pattern, fonti
  scripts/               check.py e screenshot.mjs
evals/                   due scenari di prova, come ripeterli, primi risultati
tools/                   costruisce l'edizione per la directory dei plugin di Claude (ramo `directory`, senza script)
```

## Crediti

La skill si appoggia al lavoro di altri, citato in [`NOTICE`](NOTICE) e in [`references/sources.md`](skills/unslop-artifacts/references/sources.md): motion-kit di Hugh Phan (MIT), taste-skill di Leonxlnx (MIT), unslop di Damir Sokolovsky (CC BY 4.0), Impeccable di Paul Bakaus (Apache 2.0) e la tradizione delle spiegazioni esplorabili di Bret Victor e Nicky Case. È un progetto indipendente, non affiliato a questi autori.

## Licenza

MIT, vedi [`LICENSE`](LICENSE). Le note sulle opere di terzi sono in [`NOTICE`](NOTICE). Privacy: [`PRIVACY.md`](PRIVACY.md). Per contribuire: [`CONTRIBUTING.md`](CONTRIBUTING.md).
