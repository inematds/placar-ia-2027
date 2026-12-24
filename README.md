# Placar 2027

[![Placar 2027](guia/assets/banner.jpg)](https://inematds.github.io/placar-ia-2027/guia/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## O que é

Você quer saber o que a IA vai mudar em 2027 sem cair no exagero nem no pânico. O Placar 2027 é um kit gratuito que junta as 10 maiores previsões de IA para 2027 e dá, para cada uma, o sinal que prova se aconteceu, a data de conferir e o que você faz agora. Serve para estudante, profissional de escritório, dono de empresa, quem programa e quem só quer entender. Você não precisa programar: cola um pedido na IA que já usa e ela mostra as 3 previsões que mais mexem com você. O placar do guia funciona no navegador, sem instalar nada.

## 📖 Guia de uso

Guia completo (landing + passo a passo): **https://inematds.github.io/placar-ia-2027/guia/**

🎬 Vídeo: https://www.youtube.com/watch?v=ruIUfQNdQeo

## Para começar: cole este pedido na sua IA

Abra o Claude, o ChatGPT ou o Gemini (site ou aplicativo), numa conversa nova, e cole:

```
Leia o Placar 2027: https://github.com/inematds/placar-ia-2027 (arquivos placar.json e PREPARE-SE.md).
São 10 previsões de IA para 2027, cada uma com o sinal que prova, a data de conferir e o que fazer agora.

1. Antes de qualquer coisa, me pergunte o que eu faço (profissão, rotina, se uso IA hoje).
2. Diga, em linguagem simples, quais 3 previsões mais mexem comigo e por quê.
3. Para cada uma, o sinal que eu devo acompanhar e onde conferir.
4. Monte um plano de 30 dias, uma ação por semana, que caiba na minha rotina.
5. Se eu uso ou vou usar agentes, diga quais das 5 travas do PREPARE-SE.md me faltam.
Não trate previsão como fato e não invente número: use só os que estão no placar, com a data.
```

Se a sua IA não abrir links, baixe o [ZIP do kit](https://github.com/inematds/placar-ia-2027/archive/refs/heads/main.zip) e anexe `placar.json` e `PREPARE-SE.md` na conversa.

**Quer só entender, sem instalar?** O placar do [guia](https://inematds.github.io/placar-ia-2027/guia/) já funciona no navegador: as marcas ficam no seu aparelho.
**Onde baixar?** Não há instalador: [ZIP do kit](https://github.com/inematds/placar-ia-2027/archive/refs/heads/main.zip) ou este repositório.

## Quanto custa

O guia, o kit e o placar são gratuitos e não há cobrança por uso. Para descobrir as suas 3 previsões, você cola um pedido na IA que já usa, e isso gasta o limite do seu plano nela. Se pensa em assinar uma IA, confira o preço no site oficial.

- **🧠 IA:** Lê o placar, pergunta o que você faz, escolhe 3 previsões e monta um plano de 30 dias. A conversa gasta o limite do seu plano na IA.
- **⚙️ Programa, sem IA:** Marcar o placar na página, ver os planos prontos por perfil, somar os pontos e gerar o relatório. Tudo roda no seu aparelho, sem gastar IA.

## O que vem no kit

Este kit serve para você trocar o exagero e o pânico sobre a IA em 2027 por sinais que se conferem, uma data para olhar e uma ação para fazer agora. Para isso, você recebe:

**As peças principais**

- **[As 10 previsões](placar.json)**: mostra, em cada previsão, o sinal que prova, onde e até quando conferir, a situação lida em 28/11/2026 e o que fazer agora.
- **[O pedido para a sua IA](prompts/pedido.md)**: orienta a IA a perguntar o que você faz, apontar as 3 previsões que mais mexem com você e montar um plano de 30 dias.
- **[As 5 travas para usar agentes](PREPARE-SE.md)**: explica 5 cuidados com agentes (IA que faz tarefas sozinha), do custo ao plano para falhas, e como começar cada um.
- **[O programa do placar](placar.py)**: mostra as previsões, guarda suas marcas e notas no computador, soma os pontos e gera um relatório. Precisa do Python 3.

**O que vem junto**

- **[5 perfis com plano de 30 dias](placar.json)**: indica 3 previsões e um plano semanal para estudante, escritório, empresa, quem programa ou curioso.
- **[7 testes automáticos](testes/test_placar.py)**: confere se as 10 previsões estão completas, se os perfis batem e se a conta dos pontos está certa. Precisa do Python 3.

---

## Instalação técnica

Pré-requisito: **Python 3** (só a biblioteca padrão; nada a instalar com pip). Tudo roda local, sem internet e sem IA.

```bash
git clone https://github.com/inematds/placar-ia-2027.git
cd placar-ia-2027

python3 placar.py ver                       # o placar inteiro, com o seu status e os pontos
python3 placar.py ver 4                     # uma previsão em detalhe (sinal, onde conferir, estado, o que fazer)
python3 placar.py perfis                    # os 5 perfis: estudante, escritorio, empresa, dev, curioso
python3 placar.py para estudante            # as 3 previsões do perfil + o plano de 30 dias
python3 placar.py marcar 4 aconteceu --nota "vi a vaga X"   # status: aconteceu | parcial | ainda-nao | nao-vai
python3 placar.py relatorio --saida meu-placar.md           # o seu placar em Markdown, com a conta
```

Pontos: `aconteceu` = 1, `parcial` = 0,5. As suas marcas ficam em `meu-placar.json` (fora do git; use `--meu <arquivo>` para outro).

### Testes

```bash
python3 testes/test_placar.py     # 7 testes, offline, em menos de 1 s
```

O que cobrem:

1. o `placar.json` tem 10 previsões, todas com título, previsão, sinal, onde conferir, data (AAAA-MM-DD), estado, data do estado e o que fazer;
2. cada perfil aponta exatamente 3 previsões que existem e tem plano de 30 dias;
3. sem nenhuma marca, o placar começa em 0 de 10 pontos, com as 10 em "ainda não";
4. marcar 1 "aconteceu" e 1 "parcial" dá 1,5 ponto, no `ver` e no `relatorio`;
5. `para <perfil>` mostra o plano de 30 dias;
6. pedir uma previsão que não existe (99) termina com erro;
7. o `placar.json` não tem crédito a terceiros (lista de termos proibidos).

### Arquivos

| Arquivo | O que é |
|---|---|
| `placar.json` | as 10 previsões (sinal, onde conferir, data, estado lido em 28/11/2026, o que fazer, cuidado) e os 5 perfis |
| `PREPARE-SE.md` | as 5 travas de quem vai trabalhar com agentes em 2027 |
| `prompts/pedido.md` | o pedido para colar na IA |
| `placar.py` | o programa de linha de comando (ver, para, marcar, relatorio) |
| `testes/test_placar.py` | os 7 testes |
| `guia/` | a página do guia (PT, `en/`, `es/`) e as imagens |

## O processo, do início ao fim

Quem faz: 🧠 sessão com o Nei · ⚙️ script/timer · 🤖 `claude -p`

1. 🧠 Conferir as fontes de cada previsão e atualizar o `placar.json` (campos `estado` e `estado_em`, e `lido_em`), com a data da leitura.
2. ⚙️ Rodar os testes: `python3 testes/test_placar.py` → 7 OK.
3. 🧠 Atualizar o guia em PT, EN e ES (`guia/index.html`, `guia/en/`, `guia/es/`) e passar pelo revisor independente.
4. 🧠 `git push` (o GitHub Pages publica pelo Actions) e colocar no portal (inema.club).
5. ⚙️ Vídeos: refazvideo pela fila do x3; quando publicados, entram na seção `#video` do guia nos 3 idiomas.
6. 🧠 Em 31/12/2027: marcar o placar com o que aconteceu (`python3 placar.py marcar …`, `relatorio`) e publicar o resultado.

## Baseado em

Fontes públicas, por previsão (lidas em 28/11/2026; previsão não é fato):

1. **IA construindo IA:** blogs oficiais da OpenAI e da Anthropic; atualizações do AI Futures Project (cenário AI 2027); METR (metr.org).
2. **Humanoides no trabalho:** comunicados da 1X, Tesla, Figure, Boston Dynamics/Hyundai, Agility e Unitree; relatórios trimestrais.
3. **Porta de entrada do emprego:** Stanford Digital Economy Lab ("Canaries in the Coal Mine"); relatórios de demissões da Challenger, Gray & Christmas; dados de emprego do seu país.
4. **Agentes fazendo o trabalho inteiro:** lançamentos de agentes da OpenAI, Google e Anthropic; pesquisas da Gartner sobre IA agêntica.
5. **Aparelho da OpenAI:** anúncios oficiais da OpenAI; imprensa de tecnologia.
6. **Óculos com IA:** lojas e anúncios da Meta, Google/Samsung e Apple.
7. **Robotáxi no mundo:** blog da Waymo; anúncios da Tesla, Zoox, Baidu Apollo Go e Pony.ai.
8. **Energia da IA:** resultados trimestrais de Microsoft, Google, Amazon e Meta; anúncios do Stargate (OpenAI) e da Meta.
9. **IA fazendo ciência:** revistas Nature e Science; comunicados da Insilico, Isomorphic Labs, OpenAI for Science e Google DeepMind.
10. **Mundos gerados por IA:** Google DeepMind (Genie), Runway, World Labs.

Veja também o kit irmão [Relógio 2027](https://inematds.github.io/relogio-2027/guia/), que refaz as contas do cenário AI 2027.

## Licença

[MIT](LICENSE) · Mais kits grátis em **https://inema.club**
