# Placar 2027

[![Placar 2027](guia/assets/banner-es.jpg)](https://inematds.github.io/placar-ia-2027/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## Qué es

Quieres saber qué va a cambiar la IA en 2027 sin caer en la exageración ni en el pánico. El Placar 2027 ("placar" es marcador en portugués) es un kit gratuito que reúne las 10 mayores predicciones de IA para 2027 y da, para cada una, la señal que prueba si ocurrió, la fecha para verificar y lo que haces ahora. Sirve para estudiantes, profesionales de oficina, dueños de empresa, quienes programan y quienes solo quieren entender. No necesitas programar: pegas un pedido en la IA que ya usas y te muestra las 3 predicciones que más te afectan. El marcador de la guía funciona en el navegador, sin instalar nada.

## 📖 Guía de uso

Guía completa (landing + paso a paso): **https://inematds.github.io/placar-ia-2027/guia/es/**

🎬 Video: https://www.youtube.com/watch?v=ruIUfQNdQeo

## Para empezar: pega este pedido en tu IA

Abre Claude, ChatGPT o Gemini (sitio o aplicación), en una conversación nueva, y pega:

```
Lee el Placar 2027: https://github.com/inematds/placar-ia-2027 (archivos placar.json y PREPARE-SE.md; están en portugués, respóndeme en español).
Son 10 predicciones de IA para 2027, cada una con la señal que la prueba, la fecha para verificar y qué hacer ahora.

1. Antes que nada, pregúntame a qué me dedico (profesión, rutina, si uso IA hoy).
2. Dime, en lenguaje simple, cuáles 3 predicciones me afectan más y por qué.
3. Para cada una, la señal que debo seguir y dónde verificarla.
4. Arma un plan de 30 días, una acción por semana, que entre en mi rutina.
5. Si uso o voy a usar agentes, dime cuáles de los 5 seguros de PREPARE-SE.md me faltan.
No trates una predicción como hecho y no inventes números: usa solo los que están en el marcador, con la fecha.
```

Si tu IA no abre enlaces, descarga el [ZIP del kit](https://github.com/inematds/placar-ia-2027/archive/refs/heads/main.zip) y adjunta `placar.json` y `PREPARE-SE.md` en la conversación.

**¿Solo quieres entender, sin instalar?** El marcador de la [guía](https://inematds.github.io/placar-ia-2027/guia/es/) ya funciona en tu navegador: las marcas quedan en tu dispositivo.
**¿Dónde descargar?** No hay instalador: [ZIP del kit](https://github.com/inematds/placar-ia-2027/archive/refs/heads/main.zip) o este repositorio.

## Cuánto cuesta

La guía, el kit y el marcador son gratuitos y no se cobra por usarlos. Para descubrir tus 3 predicciones, pegas un pedido en la IA que ya usas, y eso gasta el límite de tu plan en ella. Si piensas suscribirte a una IA, revisa el precio en el sitio oficial.

- **🧠 IA:** Lee el marcador, te pregunta a qué te dedicas, elige 3 predicciones y arma un plan de 30 días. La conversación gasta el límite de tu plan en la IA.
- **⚙️ Programa, sin IA:** Marcar el marcador en la página, ver los planes listos por perfil, sumar los puntos y generar el informe. Todo corre en tu dispositivo, sin gastar IA.

## Qué incluye el kit

Este kit te ayuda a cambiar la exageración y el pánico sobre la IA en 2027 por señales que se pueden verificar, una fecha para mirar y una acción para hacer ahora. Para eso, recibes lo siguiente:

**Las piezas principales**

- **[Las 10 predicciones](placar.json)**: muestra, en cada predicción, la señal que la prueba, dónde y hasta cuándo verificar, la situación leída el 28/11/2026 y qué hacer ahora.
- **[El pedido para tu IA (en portugués)](prompts/pedido.md)**: orienta a la IA para que te pregunte a qué te dedicas, señale las 3 predicciones que más te afectan y arme un plan de 30 días.
- **[Los 5 seguros para usar agentes (en portugués)](PREPARE-SE.md)**: explica 5 cuidados con los agentes (IA que hace tareas sola), desde el costo hasta el plan para fallas, y cómo empezar con cada uno.
- **[El programa del marcador](placar.py)**: muestra las predicciones, guarda tus marcas y notas en la computadora, suma los puntos y genera un informe. Necesita Python 3.

**Lo que viene incluido**

- **[5 perfiles con plan de 30 días](placar.json)**: indica 3 predicciones y un plan semanal para estudiante, oficina, empresa, quien programa o curioso.
- **[7 pruebas automáticas](testes/test_placar.py)**: verifica si las 10 predicciones están completas, si los perfiles coinciden y si la cuenta de los puntos está bien. Necesita Python 3.

---

## Instalación técnica

Requisito: **Python 3** (solo la biblioteca estándar; nada que instalar con pip). Todo corre en local, sin internet y sin IA. Los datos y la salida del programa están en portugués.

```bash
git clone https://github.com/inematds/placar-ia-2027.git
cd placar-ia-2027

python3 placar.py ver                       # el marcador completo, con tu estado y los puntos
python3 placar.py ver 4                     # una predicción en detalle (señal, dónde verificar, estado, qué hacer)
python3 placar.py perfis                    # los 5 perfiles: estudante, escritorio, empresa, dev, curioso
python3 placar.py para estudante            # las 3 predicciones del perfil + el plan de 30 días
python3 placar.py marcar 4 aconteceu --nota "vi la vacante X"   # estado: aconteceu | parcial | ainda-nao | nao-vai
python3 placar.py relatorio --saida meu-placar.md               # tu marcador en Markdown, con la cuenta
```

Puntos: `aconteceu` (ocurrió) = 1, `parcial` (en parte) = 0,5. Tus marcas quedan en `meu-placar.json` (fuera de git; usa `--meu <archivo>` para otro).

### Pruebas

```bash
python3 testes/test_placar.py     # 7 pruebas, sin conexión, en menos de 1 s
```

Qué cubren:

1. `placar.json` tiene 10 predicciones, todas con título, predicción, señal, dónde verificar, fecha (AAAA-MM-DD), estado, fecha del estado y qué hacer;
2. cada perfil apunta exactamente a 3 predicciones que existen y tiene plan de 30 días;
3. sin marcas, el marcador empieza en 0 de 10 puntos, con las 10 en "todavía no";
4. marcar 1 "ocurrió" y 1 "en parte" da 1,5 puntos, en `ver` y en `relatorio`;
5. `para <perfil>` muestra el plan de 30 días;
6. pedir una predicción que no existe (99) termina con error;
7. `placar.json` no tiene créditos a terceros (lista de términos prohibidos).

### Archivos

| Archivo | Qué es |
|---|---|
| `placar.json` | las 10 predicciones (señal, dónde verificar, fecha, estado leído el 28/11/2026, qué hacer, cuidado) y los 5 perfiles |
| `PREPARE-SE.md` | los 5 seguros de quien va a trabajar con agentes en 2027 (en portugués) |
| `prompts/pedido.md` | el pedido para pegar en la IA (en portugués) |
| `placar.py` | el programa de línea de comandos (ver, para, marcar, relatorio) |
| `testes/test_placar.py` | las 7 pruebas |
| `guia/` | la página de la guía (PT, `en/`, `es/`) y las imágenes |

## El proceso, de principio a fin

Quién lo hace: 🧠 sesión con Nei · ⚙️ script/timer · 🤖 `claude -p`

1. 🧠 Verificar las fuentes de cada predicción y actualizar `placar.json` (campos `estado`, `estado_em` y `lido_em`), con la fecha de lectura.
2. ⚙️ Correr las pruebas: `python3 testes/test_placar.py` → 7 OK.
3. 🧠 Actualizar la guía en PT, EN y ES (`guia/index.html`, `guia/en/`, `guia/es/`) y pasarla por el revisor independiente.
4. 🧠 `git push` (GitHub Pages publica por Actions) y ponerla en el portal (inema.club).
5. ⚙️ Videos: refazvideo por la fila del x3; cuando se publican, entran en la sección `#video` de la guía en los 3 idiomas.
6. 🧠 El 31/12/2027: marcar el marcador con lo que ocurrió (`python3 placar.py marcar …`, `relatorio`) y publicar el resultado.

## Basado en

Fuentes públicas, por predicción (leídas el 28/11/2026; una predicción no es un hecho):

1. **IA que construye IA:** blogs oficiales de OpenAI y Anthropic; actualizaciones del AI Futures Project (escenario AI 2027); METR (metr.org).
2. **Humanoides trabajando:** comunicados de 1X, Tesla, Figure, Boston Dynamics/Hyundai, Agility y Unitree; informes trimestrales.
3. **La puerta de entrada al empleo:** Stanford Digital Economy Lab ("Canaries in the Coal Mine"); informes de despidos de Challenger, Gray & Christmas; datos de empleo de tu país.
4. **Agentes que hacen el trabajo completo:** lanzamientos de agentes de OpenAI, Google y Anthropic; estudios de Gartner sobre IA agéntica.
5. **Aparato de OpenAI:** anuncios oficiales de OpenAI; prensa de tecnología.
6. **Gafas con IA:** tiendas y anuncios de Meta, Google/Samsung y Apple.
7. **Robotaxi en el mundo:** blog de Waymo; anuncios de Tesla, Zoox, Baidu Apollo Go y Pony.ai.
8. **Energía de la IA:** resultados trimestrales de Microsoft, Google, Amazon y Meta; anuncios del Stargate (OpenAI) y de Meta.
9. **IA que hace ciencia:** revistas Nature y Science; comunicados de Insilico, Isomorphic Labs, OpenAI for Science y Google DeepMind.
10. **Mundos generados por IA:** Google DeepMind (Genie), Runway, World Labs.

Mira también el kit hermano [Relógio 2027](https://inematds.github.io/relogio-2027/guia/es/), que rehace las cuentas del escenario AI 2027.

## Licencia

[MIT](LICENSE) · Más kits gratis en **https://inema.club**
