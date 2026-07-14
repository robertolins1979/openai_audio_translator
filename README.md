# OpenAI Audio Translator

> Script Python didático demonstrando a criação de pipelines integrados de áudio e fala (TTS & Whisper) com o SDK da OpenAI.

---

## 🛠️ Tecnologias Utilizadas

![Python](https://img.shields.io/badge/Python-3.13-blue.svg) ![UV](https://img.shields.io/badge/Package_Manager-UV-7a2eec.svg) ![OpenAI API](https://img.shields.io/badge/OpenAI_API-tts--1%20%26%20whisper--1-orange.svg) ![License](https://img.shields.io/badge/License-MIT-green.svg)

---

## 📋 Sobre o Projeto

Este projeto demonstra a manipulação e orquestração de mídias de áudio utilizando o SDK da OpenAI. O script roda um pipeline completo auto-suficiente:
1.  Gera um áudio artificial falado em português (`input_portuguese.mp3`) com o modelo de síntese de voz **Text-to-Speech (TTS)**.
2.  Lê esse arquivo binário de áudio de volta e gera a transcrição textual exata usando o modelo **Whisper** (Speech-to-Text).
3.  Traduz o texto transcrito para o inglês usando o `gpt-4o-mini`.
4.  Gera e grava um novo arquivo de áudio falado em inglês (`output_english.mp3`) com a fala traduzida (TTS).

### 🗂️ Estrutura de Pastas e Arquivos

* **`main.py`**: Script contendo os quatro passos integrados de geração, transcrição, tradução e nova síntese de áudio.
* **`.env`**: Arquivo de configuração de variáveis sensíveis.
* **`.gitignore`**: Ignora ambientes locais e arquivos binários de áudio gerados nos testes.
* **`pyproject.toml` & `uv.lock`**: Gerenciador de pacotes e ambientes do projeto.

---

## 🚀 Instalação e Execução

### Pré-requisitos
* Ter o gerenciador de pacotes [UV](https://github.com/astral-sh/uv) instalado no sistema.

### Passo 1: Configurar Variáveis de Ambiente
Certifique-se de ter o arquivo `.env` configurado:
```env
OPENAI_API_KEY=sua_chave_de_api_aqui
```

### Passo 2: Executar o Projeto
Rode o pipeline completo:
```bash
uv run python main.py
```

*Nota:* Ao término, os arquivos `input_portuguese.mp3` e `output_english.mp3` estarão disponíveis na raiz da pasta para reprodução.

---

## 👤 Desenvolvedor

* **Nome:** Roberto Lins
* **E-mail:** [robertolins1979@gmail.com](mailto:robertolins1979@gmail.com)

---

## ⚖️ Licença

Este projeto é de código aberto e está licenciado sob os termos da licença MIT.
