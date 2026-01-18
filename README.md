# Shorty - URL Shortener

Um encurtador de URLs simples, rápido e eficiente desenvolvido com Python e Flask.

## Funcionalidades

- Encurtamento de URLs longas.
- Suporte a IDs personalizados (slugs).
- Contador de cliques para cada link.
- Painel de estatísticas básico.
- Interface moderna e responsiva.

## Tecnologias

- **Backend:** Python 3 + Flask
- **Frontend:** HTML5, CSS3 (Bootstrap 5)
- **Armazenamento:** JSON (Simples e sem necessidade de DB externo)

## Instalação e Uso



2. Crie um ambiente virtual:
   ```bash
   python -m venv venv
   source venv/bin/activate  
   ```

3. Instale as dependências:
   ```bash
   pip install Flask
   ```

4. Inicie a aplicação:
   ```bash
   python app.py
   ```

5. Acesse `http://127.0.0.1:5000` no seu navegador.

## Estrutura do Projeto

- `app.py`: Lógica principal e rotas.
- `templates/`: Arquivos HTML.
- `data/`: Armazenamento dos links encurtados.
- `static/`: Arquivos estáticos (CSS/JS).
