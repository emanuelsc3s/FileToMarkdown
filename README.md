# FileToMarkdown

Conversor de documentos Microsoft Office (Word e PowerPoint) para formato Markdown usando a biblioteca MarkItDown da Microsoft.

## 📋 Sobre o Projeto

Este projeto foi desenvolvido para facilitar a conversão em lote de documentos do Microsoft Office para o formato Markdown. É especialmente útil para documentação, materiais de treinamento e conteúdo que precisa ser versionado e facilmente editável.

## 🚀 Funcionalidades

- ✅ Conversão de arquivos Word (.doc e .docx) para Markdown
- ✅ Conversão de apresentações PowerPoint (.pptx) para Markdown
- ✅ Processamento em lote de múltiplos arquivos
- ✅ Preservação da estrutura e formatação dos documentos
- ✅ Geração automática de nomes de arquivos de saída

## 📁 Estrutura do Projeto

```
FileToMarkdown/
├── docs/              # Documentos originais (.doc, .docx, .pptx)
│   └── md/           # Arquivos markdown convertidos (saída)
├── markitdown/       # Ferramentas e scripts de conversão
│   └── convert_docs.py
├── CLAUDE.md         # Instruções para Claude Code
└── README.md         # Este arquivo
```

## 🛠️ Instalação

### Pré-requisitos

- Python 3.7 ou superior
- pip (gerenciador de pacotes Python)

### Configuração

1. Clone o repositório:
```bash
git clone <url-do-repositorio>
cd FileToMarkdown
```

2. Instale a biblioteca MarkItDown:
```bash
pip install markitdown
```

## 📖 Como Usar

### Conversão de Documentos

1. Coloque seus arquivos Word (.doc, .docx) e PowerPoint (.pptx) na pasta `docs/`

2. Execute o script de conversão:
```bash
cd markitdown
python convert_docs.py
```

3. Os arquivos convertidos estarão disponíveis em `docs/md/`

### Exemplo de Uso

```python
from markitdown import MarkItDown

# Criar instância do conversor
md = MarkItDown()

# Converter um arquivo
result = md.convert("documento.docx")

# Salvar resultado
with open("documento.md", "w", encoding="utf-8") as f:
    f.write(result.text_content)
```

## 🔧 Tecnologias Utilizadas

- **Python** - Linguagem de programação
- **MarkItDown** - Biblioteca da Microsoft para conversão de documentos
- Suporte para múltiplos formatos de documentos Office

## 📝 Formatos Suportados

| Formato | Extensão | Status |
|---------|----------|--------|
| Word 97-2003 | .doc | ✅ Suportado |
| Word | .docx | ✅ Suportado |
| PowerPoint | .pptx | ✅ Suportado |

## 🤝 Contribuindo

Contribuições são bem-vindas! Sinta-se à vontade para:

1. Fazer fork do projeto
2. Criar uma branch para sua feature (`git checkout -b feature/MinhaFeature`)
3. Commit suas mudanças (`git commit -m 'Adiciona nova feature'`)
4. Push para a branch (`git push origin feature/MinhaFeature`)
5. Abrir um Pull Request

## 📄 Licença

Este projeto é de código aberto e está disponível sob a licença MIT.

## 👤 Autor

**Emanuel**

## 🙏 Agradecimentos

- Microsoft pelo desenvolvimento da biblioteca MarkItDown
- Comunidade open source

## 📞 Suporte

Para reportar bugs ou solicitar novas funcionalidades, por favor abra uma issue no GitHub.

---

⭐ Se este projeto foi útil para você, considere dar uma estrela no GitHub!
