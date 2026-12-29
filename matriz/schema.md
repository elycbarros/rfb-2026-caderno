# Esquema da matriz (um JSON por edital)

```json
{
  "edital": "anpd-2026",
  "orgao": "ANPD",
  "banca": "Cebraspe",
  "cargo": "Especialista em Regulação de Proteção de Dados",
  "formacao": "Dados e Regulação",
  "prova": "2027-04-18",
  "itens": [
    {
      "codigo": "ANPD-BAS-001",
      "tipo": "basicos | especificos",
      "materia": "LGPD e regulação",
      "tema": "Bases legais do tratamento (art. 7º)",
      "texto_edital": "transcrição literal do item do conteúdo programático",
      "fontes": ["fontes/lgpd-lei-13709.md"],
      "status": "pendente | gerado | revisado"
    }
  ]
}
```

Regras: um objeto por item do conteúdo programático; `texto_edital` literal; código estável (nunca renumerar depois de gerar mapas); status atualizado a cada lote.
