# Audit of `skills/escrita-natural/README.md`

- **Words**: 629 · **Lines**: 68
- **What the file is for**: the human-facing README of the standalone upstream repo `JoaoAreias/escrita-natural`, vendored here; it describes the skill, how to install it and gives an example. No agent loads it: the harness reads `SKILL.md`, and `SKILL.md` points only to `references/*.md`.
- **Files read completely besides this one**: `skills/escrita-natural/SKILL.md`, `README.md` (root, L1-L32 and L225-L270, the install section and the skill tables that name this skill), `install.sh` (skills section, L1-L61, by grep), `skills/escrita-natural/LICENSE` (header), `skills/escrita-natural/references/ai-speech-pt.md` (L1-L3, header with credits), `skills/escrita-natural/references/translationese-pt.md` (L1-L12, header)

## Summary

The file gives no instruction to an agent. Nothing in the repo names it (`rg "escrita-natural/README"` finds nothing), and the harness loads only `SKILL.md`. Within this repo, its install section (L35-L43) is wrong: it says to clone the standalone repo and copy the folder by hand, while the root README installs every skill with `./install.sh`, which overwrites that folder on each run. About half the file (326 words: contents list, when to use, install, example, credits) repeats `SKILL.md`, the root README or the references. The example (L45-L55) is a word-for-word copy of `SKILL.md` L150-L158. If the README stays as human docs, it could drop to about 174 words. Deleting it loses nothing an agent uses.

## 1. Too verbose

| Lines | Words now | Words after | Quote (start of the passage) | Shorter wording |
| --- | ---: | ---: | --- | --- |
| L3-L15 | 179 | 95 | "Texto gerado por IA em português costuma soar artificial de dois jeitos. Ou parece traduzido do inglês…" | Skill para o Claude escrever português como um brasileiro escreveria, sem cara de tradução nem de IA. **Cara de tradução**: o sotaque de traduzir palavra por palavra em vez de reescrever pelo sentido. Falso cognato (*realizar* por *perceber*), passiva demais, pronome e possessivo sobrando (*ele levantou a sua mão*), conector calcado, vocabulário sem graça. Raramente errado, só estrangeiro. **Cara de IA**: o registro de chatbot. Importância inflada, gerúndio pra fingir profundidade, "Ótima pergunta!", "o futuro é promissor", tudo em trio. Pode estar em português perfeito e ainda assim entregar que não foi gente que escreveu. (The tagline L3, the intro L5 and the two subsections L9-L15 say the same thing twice.) |
| L19-L21 | 100 | 67 | "A ideia central vem da teoria interpretativa da tradução: em vez de verter o inglês direto, você descarta a forma…" | A skill segue a teoria interpretativa da tradução: em vez de verter o inglês, guarda só o sentido e reescreve do zero, como um brasileiro escreveria pra aquele público, buscando o mesmo efeito no leitor. Trata cara de tradução e cara de IA separadamente e fecha com uma revisão: "um brasileiro escreveria isso espontaneamente?" e "isso soa como pessoa ou como chatbot?", e corrige o que sobrou. |

Smaller passages: none.

## 2. Contradictions

| Lines here | Quote here | Other file and lines | Quote there | Why they conflict | Which should win | Confidence |
| --- | --- | --- | --- | --- | --- | --- |
| L37-L43 | "Clone o repositório ou baixe e descompacte o ZIP: … `git clone https://github.com/JoaoAreias/escrita-natural.git` … Copie essa pasta pro diretório de skills do Claude" | `README.md` L7-L11, L25-L26; `install.sh` L54-L61 | "git pull / ./install.sh" … "copies every `skills/<name>/` folder that has a `SKILL.md` into `~/.claude/skills/<name>/`"; install.sh: `rm -rf "$CLAUDE_DIR/skills/$name"` then `cp -r "$dir" …` | Two different install procedures and sources for the same skill. In this repo the skill is installed by `install.sh` from this repo's copy, and `install.sh` deletes and replaces `~/.claude/skills/escrita-natural/` on every run, so a manual copy from the upstream clone would be overwritten (and this repo's copy may diverge from upstream, since vendored skills are forkable). | Root `README.md` / `install.sh`; delete L35-L43 here. | high |

## 3. Already covered elsewhere

| Lines here | Quote here | Other file and lines | Kind (identical, paraphrase, summary) | Single home |
| --- | --- | --- | --- | --- |
| L45-L55 | "Antes (traduzido e com cara de IA): > Nós estamos extremamente empolgados em anunciar…" … "Mesma mensagem, sem a estrutura do inglês…" | `skills/escrita-natural/SKILL.md` L148-L158 | identical (before and after texts word for word; the closing line paraphrases L158) | `skills/escrita-natural/SKILL.md` (where the agent uses it) |
| L35-L43 | "Clone o repositório ou baixe e descompacte o ZIP" … "Copie essa pasta pro diretório de skills do Claude" | `README.md` L7-L26 | paraphrase (a different, conflicting procedure for the same job; see section 2) | root `README.md` |
| L29-L33 | "Vale pra quase qualquer texto em português que uma pessoa vai ler: post, artigo, email…" … "Não vale pra código, dado bruto ou texto técnico…" | `skills/escrita-natural/SKILL.md` L4 (description), L143 | paraphrase | `skills/escrita-natural/SKILL.md` description (it is what triggers the skill) |
| L23-L27 | "`SKILL.md`: o método, os cinco sinais de texto traduzido, os sete grupos de cara de IA…" | `skills/escrita-natural/SKILL.md` L46, L86; `references/translationese-pt.md` L1-L3; `references/ai-speech-pt.md` L1-L3 | summary | `skills/escrita-natural/SKILL.md` L46 and L86 (the pointers the agent follows) |
| L57-L59 | "A parte de cara de IA é adaptada do guia \"Signs of AI writing\" da Wikipédia (projeto WikiProject AI Cleanup) e da skill humanizer." | `references/ai-speech-pt.md` L3; `SKILL.md` L86, L129, L44-L70 (the five universals as Part 1 headings) | paraphrase | `references/ai-speech-pt.md` L3 for the attribution; `SKILL.md` Part 1 for the universals |

Total: 326 words (78 + 70 + 66 + 63 + 49).

## 4. Serves no purpose

| Lines | Words | Quote | Why |
| --- | ---: | --- | --- |
| L65-L67 | 12 | "*Este README foi gerado por IA (Claude), usando a própria skill.*" | A note about how the README was made. It is not an instruction, it helps no reader write Portuguese, and nothing reads it. |

Framing note (not counted twice): the whole file has no agent reader. `rg -n "escrita-natural/README|README" skills/ agents/` finds no pointer to it, the harness loads only `SKILL.md`, and the root `README.md` L245 and L255 already give the one-line description and the upstream link a human needs. `install.sh` copies it into `~/.claude/skills/escrita-natural/` only because it copies whole folders. Its only purpose is as the human README of the upstream repo. Confidence that deleting the file loses nothing an agent uses: high. Whether to keep it for human readers is the owner's decision. The MIT notice lives in `LICENSE`, so L61-L63 can go with the file.

## Totals

- Words now: 629
- Words saved by shortening: 117
- Words that are covered elsewhere and could go from this file: 326
- Words that serve no purpose: 12
- Estimated words left: 174 (0 if the file is deleted)
