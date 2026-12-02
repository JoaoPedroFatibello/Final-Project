# 🌎 Clima em Perspectiva

**Um bot de Discord que consulta projeções de temperatura da NASA POWER e apresenta informações sobre possíveis mudanças climáticas e formas de ajudar a combatê-las.**

**Autor(es):** [Seu nome ou nome dos integrantes]

---

## 📌 1. Descrição do projeto

O **Clima em Perspectiva** é um projeto desenvolvido em Python com o objetivo de tornar informações sobre mudanças climáticas mais acessíveis.

Por meio de um bot no Discord, o usuário informa as coordenadas geográficas de uma região (longitude e latitude). O programa consulta a API NASA POWER Projection, obtém projeções de temperatura para os anos de 2030 e 2031 e compara os resultados.

Depois da análise, o bot identifica os maiores aumentos entre os indicadores de temperatura analisados e apresenta sugestões de ações que podem contribuir para a redução das emissões de gases de efeito estufa e para o combate ao aquecimento global.

### 🎯 Objetivos

- Divulgar informações sobre projeções climáticas.
- Demonstrar como APIs podem ser utilizadas para obter dados científicos.
- Incentivar a conscientização sobre as mudanças climáticas.
- Apresentar medidas que ajudam a reduzir os impactos das atividades humanas no clima.

### 🌱 Possíveis aplicações

- Projetos escolares e apresentações sobre mudanças climáticas.
- Atividades de educação e conscientização ambiental.
- Consulta demonstrativa de projeções de temperatura para diferentes localidades.
- Divulgação de práticas sustentáveis.

---

## ⚙️ 2. Funções e recursos

O projeto utiliza Python, a biblioteca Discord.py e a API NASA POWER.

### 📍 Recebimento de coordenadas

O bot recebe a longitude e a latitude informadas pelo usuário por meio de um comando no Discord.

Exemplo:

```text
!climate_changes -46.6 -23.5
```

As coordenadas acima são apenas um exemplo de localização.

### ✅ Validação das coordenadas

Antes de realizar a consulta, o programa verifica se os valores informados são numéricos e se estão dentro dos limites aceitos:

- Longitude: de -180 a 180.
- Latitude: de -59.875 a 89.875, considerando a cobertura utilizada pela API.

Caso os valores sejam inválidos, o bot envia uma mensagem explicando o problema.

### 🛰️ Consulta à NASA POWER

O programa utiliza a NASA POWER Projection API para obter projeções climáticas.

Principais parâmetros utilizados:

| Parâmetro | Configuração |
|---|---|
| `community` | AG |
| `parameters` | T2M e T2M_MAX |
| `scenario` | SSP3-7.0 (`ssp370`) |
| `model` | ensemble |
| `start` | 203001 |
| `end` | 203112 |
| `format` | JSON |

Os indicadores consultados são:

- **T2M:** temperatura média do ar a 2 metros.
- **T2M_MAX:** temperatura máxima do ar a 2 metros.

### 📊 Análise dos dados

Após receber os dados da API, o programa:

1. Separa os valores correspondentes a 2030 e 2031.
2. Desconsidera valores inválidos identificados pelo código como `-999`.
3. Calcula as médias anuais dos indicadores.
4. Calcula a diferença entre os anos.
5. Organiza as variações em ordem decrescente.
6. Identifica os dois maiores aumentos entre os indicadores analisados.

### 💡 Recomendações com estruturas condicionais

O projeto utiliza estruturas `if` e `elif` para verificar quais indicadores apresentaram os maiores aumentos.

Com base nessa identificação, o bot apresenta recomendações relacionadas a cada indicador, como:

- Preservar florestas e combater o desmatamento.
- Plantar árvores e recuperar áreas degradadas.
- Incentivar o uso de energias renováveis.
- Reduzir o consumo de combustíveis fósseis.
- Utilizar transportes coletivos.
- Ampliar áreas verdes nas cidades.
- Economizar energia elétrica e evitar desperdícios.

As recomendações são medidas gerais de mitigação das mudanças climáticas.

---

## 🖥️ 3. Demonstrando como o projeto funciona

O funcionamento do projeto pode ser dividido em cinco etapas:

```text
USUÁRIO
   |
   | Informa longitude e latitude
   v
BOT DO DISCORD
   |
   | Valida as coordenadas
   v
NASA POWER API
   |
   | Retorna os dados de temperatura
   v
ANÁLISE EM PYTHON
   |
   | Calcula e compara os indicadores
   v
RESPOSTA NO DISCORD
   |
   | Apresenta resultados e recomendações
   v
CONSCIENTIZAÇÃO AMBIENTAL
```

### Exemplo de utilização

O usuário digita no Discord:

```text
!climate_changes -46.6 -23.5
```

O bot inicia a consulta e, após receber os dados, apresenta:

- Latitude e longitude consultadas.
- Cenário climático utilizado.
- Temperatura média projetada para 2030 e 2031.
- Temperatura máxima projetada para 2030 e 2031.
- Diferenças entre os dois anos.
- Os dois indicadores com maiores aumentos.
- Recomendações para ajudar a combater as mudanças climáticas.

### 📷 Capturas de tela

Adicione nesta seção imagens reais do bot funcionando no Discord.

Sugestão de organização:

```text
README.md
imagens/
   comando-discord.png
   resultado-consulta.png
   recomendacoes.png
```

Depois, insira as imagens no README usando:

```markdown
![Comando utilizado no Discord](imagens/comando-discord.png)

![Resultado da consulta](imagens/resultado-consulta.png)

![Recomendações do bot](imagens/recomendacoes.png)
```

---

## 💻 4. Instalação e uso do projeto

### Pré-requisitos

Para executar o projeto, é necessário ter:

- Python 3.10 ou superior.
- Uma conta no Discord.
- Um aplicativo de bot criado no [Discord Developer Portal](https://discord.com/developers/applications).
- Conexão com a internet.

### 1. Instale as bibliotecas

No terminal, execute:

```bash
pip install requests discord.py
```

A biblioteca `asyncio` já faz parte da biblioteca padrão do Python.

### 2. Configure o bot no Discord

1. Acesse o Discord Developer Portal.
2. Crie uma aplicação e adicione um bot.
3. Ative a opção **Message Content Intent** nas configurações do bot.
4. Convide o bot para o servidor desejado, concedendo as permissões necessárias.
5. Copie o token do bot.

**Importante:** não publique o token no GitHub. Utilize uma variável de ambiente ou outro método seguro para armazená-lo.

### 3. Configure o código

No final do arquivo Python, configure o token de forma segura. Por exemplo, utilizando uma variável de ambiente:

```python
import os

bot.run(os.getenv("DISCORD_TOKEN"))
```

Antes de executar, defina a variável `DISCORD_TOKEN` no seu ambiente.

### 4. Execute o projeto

No terminal, entre na pasta do projeto e execute:

```bash
python main.py
```

Substitua `main.py` pelo nome do arquivo Python utilizado no projeto.

### 5. Utilize o comando no Discord

Com o bot online, digite:

```text
!climate_changes LONGITUDE LATITUDE
```

Exemplo:

```text
!climate_changes -46.6 -23.5
```

O bot realizará a consulta e enviará os resultados no canal do Discord.

---

## 💬 5. Feedback e participação

A participação de outros usuários e desenvolvedores é importante para melhorar o projeto.

Você pode contribuir das seguintes maneiras:

- Testando o bot com diferentes coordenadas.
- Relatando erros ou dificuldades durante a utilização.
- Sugerindo melhorias na apresentação dos dados.
- Indicando novos recursos ou indicadores climáticos que poderiam ser adicionados.
- Compartilhando ideias para tornar o projeto mais acessível e informativo.

Para enviar sugestões ou relatar problemas, utilize a aba **Issues** deste repositório no GitHub.

Contribuições ao código também podem ser enviadas por meio de **Pull Requests**.

---

## 🌍 6. Conclusão

O **Clima em Perspectiva** demonstra como a programação pode ser utilizada para aproximar a tecnologia de questões ambientais importantes.

Ao integrar Python, Discord e a API NASA POWER, o projeto transforma dados de projeção de temperatura em informações mais simples de consultar e compreender.

Além de apresentar dados, o bot incentiva a reflexão sobre as mudanças climáticas e divulga ações que podem contribuir para a redução de seus impactos.

O projeto também pode ser expandido futuramente com novos indicadores, períodos de análise e recursos de visualização.

**A tecnologia pode ajudar a compreender os desafios ambientais e incentivar atitudes mais sustentáveis.**

---

## 📚 7. Fontes e tecnologias

- [NASA POWER](https://power.larc.nasa.gov/) — fonte dos dados e projeções climáticas.
- [NASA POWER API Documentation](https://power.larc.nasa.gov/docs/) — documentação da API.
- [Python](https://www.python.org/) — linguagem utilizada no desenvolvimento.
- [discord.py](https://discordpy.readthedocs.io/) — biblioteca para integração com o Discord.

---

**Obrigado por conhecer o projeto! 🌱**

Dúvidas, sugestões e contribuições são bem-vindas.
