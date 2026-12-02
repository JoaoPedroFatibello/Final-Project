
import requests
import discord
import asyncio
import os
from discord.ext import commands


# ==========================================
# 1. CONFIGURAÇÕES DA NASA POWER
# ==========================================

url = "https://power.larc.nasa.gov/api/projection/monthly/point"

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)


# ==========================================
# 2. BUSCAR DADOS NA NASA POWER
# ==========================================

def get_climate_data(longitude, latitude):

    params = {
        "longitude": longitude,
        "latitude": latitude,
        "community": "AG",
        "parameters": "T2M,T2M_MAX",
        "scenario": "ssp370",
        "model": "ensemble",
        "start": "202801",
        "end": "202912",
        "format": "JSON",
        "time-standard": "UTC"
    }

    response = requests.get(url, params=params, timeout=30)
    response.raise_for_status()

    return response.json()


# ==========================================
# 3. EXTRAIR OS DADOS DE TEMPERATURA
# ==========================================

def extrair_temperatura(dados, nome_parametro):

    parametros = dados["properties"]["parameter"]

    if nome_parametro not in parametros:
        raise KeyError(f"Parâmetro {nome_parametro} não encontrado.")

    cenarios = parametros[nome_parametro]

    if "ssp370" in cenarios:
        valores = cenarios["ssp370"]
    elif "SSP370" in cenarios:
        valores = cenarios["SSP370"]
    else:
        raise KeyError("Cenário SSP370 não encontrado.")

    return valores


# ==========================================
# 4. CALCULAR MÉDIAS ANUAIS
# ==========================================

def calcular_medias(valores):

    dados_2028 = []
    dados_2029 = []

    for data, temperatura in valores.items():

        temperatura = float(temperatura)

        # Ignorar valores inválidos da NASA
        if temperatura == -999:
            continue

        ano = data[:4]

        if ano == "2028":
            dados_2028.append(temperatura)

        elif ano == "2029":
            dados_2029.append(temperatura)

    if not dados_2028 or not dados_2029:
        raise ValueError("Não existem dados suficientes para os dois anos.")

    media_2028 = sum(dados_2028) / len(dados_2028)
    media_2029 = sum(dados_2029) / len(dados_2029)

    return media_2028, media_2029


# ==========================================
# 5. COMANDO DO DISCORD
# ==========================================

@bot.command()
async def climate_changes(ctx, user_longitude: float, user_latitude: float):

    await ctx.send("🌎 Analisando as projeções climáticas da região...")

    try:

        # Verificar coordenadas
        if not -180 <= user_longitude <= 180:
            await ctx.send("❌ Longitude inválida!")
            return

        if not -59.875 <= user_latitude <= 89.875:
            await ctx.send("❌ Latitude inválida!")
            return

        # Consultar NASA POWER
        dados = await asyncio.to_thread(
            get_climate_data,
            user_longitude,
            user_latitude
        )

        # Extrair temperaturas
        temperatura_media = extrair_temperatura(dados, "T2M")
        temperatura_maxima = extrair_temperatura(dados, "T2M_MAX")

        # Calcular médias
        media_2028, media_2029 = calcular_medias(temperatura_media)

        maxima_2028, maxima_2029 = calcular_medias(temperatura_maxima)

        # Calcular diferenças
        diferenca_media = media_2029 - media_2028
        diferenca_maxima = maxima_2029 - maxima_2028

        # ==========================================
        # 6. APRESENTAR RESULTADOS
        # ==========================================

        mensagem = (
            "🌎 **PROJEÇÃO DAS MUDANÇAS CLIMÁTICAS**\n\n"

            f"📍 Latitude: {user_latitude}\n"
            f"📍 Longitude: {user_longitude}\n\n"

            "📊 **TEMPERATURA MÉDIA**\n"
            f"2028: {media_2028:.2f} °C\n"
            f"2029: {media_2029:.2f} °C\n"
            f"Variação: {diferenca_media:+.2f} °C\n\n"

            "🔥 **TEMPERATURA MÁXIMA**\n"
            f"2028: {maxima_2028:.2f} °C\n"
            f"2029: {maxima_2029:.2f} °C\n"
            f"Variação: {diferenca_maxima:+.2f} °C\n\n"

            "📌 Cenário analisado: SSP3-7.0"
        )

        await ctx.send(mensagem)

        # ==========================================
        # 7. IDENTIFICAR AS DUAS MAIORES VARIAÇÕES
        # ==========================================

        mudancas = [
            ("Temperatura média", diferenca_media),
            ("Temperatura máxima", diferenca_maxima)
        ]

        mudancas.sort(key=lambda item: item[1], reverse=True)

        primeira_mudanca = mudancas[0]
        segunda_mudanca = mudancas[1]

        # ==========================================
        # 8. RECOMENDAÇÕES PARA A PRIMEIRA MUDANÇA
        # ==========================================

        await ctx.send(
            f"⚠️ **PRINCIPAL VARIAÇÃO IDENTIFICADA: {primeira_mudanca[0]}**"
        )

        if primeira_mudanca[0] == "Temperatura média":

            await ctx.send(
                "🌳 **Como ajudar a prevenir o aumento da temperatura média:**\n"
                "• Preservar florestas e combater o desmatamento.\n"
                "• Incentivar o plantio de árvores.\n"
                "• Utilizar fontes de energia renováveis.\n"
                "• Reduzir a utilização de combustíveis fósseis."
            )

        elif primeira_mudanca[0] == "Temperatura máxima":

            await ctx.send(
                "🌱 **Como ajudar a prevenir o aumento da temperatura máxima:**\n"
                "• Aumentar a arborização das cidades.\n"
                "• Preservar parques e áreas verdes.\n"
                "• Reduzir a emissão de gases de efeito estufa.\n"
                "• Incentivar o transporte público e a bicicleta."
            )

        # ==========================================
        # 9. RECOMENDAÇÕES PARA A SEGUNDA MUDANÇA
        # ==========================================

        await ctx.send(
            f"⚠️ **SEGUNDA MAIOR VARIAÇÃO: {segunda_mudanca[0]}**"
        )

        if segunda_mudanca[0] == "Temperatura média":

            await ctx.send(
                "🌍 **Outras medidas importantes:**\n"
                "• Economizar energia elétrica.\n"
                "• Evitar o desperdício de recursos naturais.\n"
                "• Incentivar o consumo consciente."
            )

        elif segunda_mudanca[0] == "Temperatura máxima":

            await ctx.send(
                "🏙️ **Outras medidas importantes:**\n"
                "• Criar mais parques e jardins.\n"
                "• Reduzir a poluição dos veículos.\n"
                "• Incentivar construções sustentáveis."
            )

        # ==========================================
        # 10. VERIFICAR SE HOUVE AUMENTO
        # ==========================================

        if diferenca_media <= 0 and diferenca_maxima <= 0:

            await ctx.send(
                "✅ Não foi identificado aumento nas temperaturas "
                "comparando 2028 com 2029. "
                "Isso não significa que as mudanças climáticas "
                "deixaram de ser um problema."
            )

        await ctx.send(
            "🌎 **Lembre-se:** pequenas ações individuais ajudam, "
            "mas políticas públicas, preservação ambiental e "
            "redução das emissões também são fundamentais."
        )

    except requests.exceptions.RequestException as erro:

        await ctx.send(
            f"❌ Erro ao consultar a NASA POWER: {erro}"
        )

    except (KeyError, ValueError, TypeError, ZeroDivisionError) as erro:

        await ctx.send(
            f"❌ Erro ao interpretar os dados recebidos: {erro}"
        )

    except Exception as erro:

        await ctx.send(
            f"❌ Ocorreu um erro inesperado: {erro}"
        )


# ==========================================
# 11. INICIAR O BOT
# ==========================================

token = "seu token"

if not token:

    print("ERRO: Token do Discord não encontrado!")
    print("Configure a variável DISCORD_TOKEN no terminal.")

else:

    print("Bot iniciado com sucesso!")
    bot.run(token)
