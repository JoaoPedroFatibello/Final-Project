
import requests
import discord
import asyncio
from discord.ext import commands


# URL da NASA POWER Projection API
url = "https://power.larc.nasa.gov/api/projection/monthly/point"


# Configuração do bot Discord
intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)


# Função que consulta a NASA POWER
def get_climate_data(longitude, latitude):

    params = {
        "longitude": longitude,
        "latitude": latitude,
        "community": "AG",
        "parameters": "T2M,T2M_MAX",
        "scenario": "ssp370",
        "model": "ensemble",
        "start": "203001",
        "end": "203112",
        "format": "JSON",
        "time-standard": "UTC"
    }

    response = requests.get(
        url,
        params=params,
        timeout=30
    )

    response.raise_for_status()

    return response.json()


# Comando do Discord
@bot.command()
async def climate_changes(ctx, user_longitude, user_latitude):

    # Converte as coordenadas para números
    try:
        longitude = float(user_longitude)
        latitude = float(user_latitude)

    except ValueError:
        await ctx.send(
            "❌ Informe a longitude e latitude corretamente."
        )
        return

    # Verifica se as coordenadas são válidas
    if not -180 <= longitude <= 180:
        await ctx.send("❌ Longitude inválida.")
        return

    if not -59.875 <= latitude <= 89.875:
        await ctx.send(
            "❌ Latitude fora da cobertura da API."
        )
        return

    await ctx.send(
        "🌎 Consultando projeções climáticas da NASA..."
    )

    try:
        # Executa a requisição sem bloquear o Discord
        dados = await asyncio.to_thread(
            get_climate_data,
            longitude,
            latitude
        )

        # Acessa os dados retornados pela API
        parametros = dados["properties"]["parameter"]

        temperatura_media = parametros["T2M"]["ssp370"]
        temperatura_maxima = parametros["T2M_MAX"]["ssp370"]

        # Separa os dados por ano
        anos = {
            "2030": [],
            "2031": []
        }

        maximas = {
            "2030": [],
            "2031": []
        }

        for data, valor in temperatura_media.items():

            ano = data[:4]

            if ano in anos and valor != -999:
                anos[ano].append(valor)

        for data, valor in temperatura_maxima.items():

            ano = data[:4]

            if ano in maximas and valor != -999:
                maximas[ano].append(valor)

        # Calcula as médias anuais
        media_2030 = sum(anos["2030"]) / len(anos["2030"])
        media_2031 = sum(anos["2031"]) / len(anos["2031"])

        maxima_2030 = sum(maximas["2030"]) / len(maximas["2030"])
        maxima_2031 = sum(maximas["2031"]) / len(maximas["2031"])

        # Calcula as diferenças entre os anos
        diferenca_media = media_2031 - media_2030
        diferenca_maxima = maxima_2031 - maxima_2030

        # Monta a mensagem inicial
        mensagem = (
            f"🌡️ **Projeção de mudanças climáticas**\n\n"
            f"📍 Latitude: `{latitude}`\n"
            f"📍 Longitude: `{longitude}`\n"
            f"📊 Cenário: `SSP3-7.0`\n\n"

            f"**Temperatura média projetada:**\n"
            f"• 2030: `{media_2030:.2f} °C`\n"
            f"• 2031: `{media_2031:.2f} °C`\n"
            f"• Diferença: `{diferenca_media:+.2f} °C`\n\n"

            f"**Temperatura máxima projetada:**\n"
            f"• 2030: `{maxima_2030:.2f} °C`\n"
            f"• 2031: `{maxima_2031:.2f} °C`\n"
            f"• Diferença: `{diferenca_maxima:+.2f} °C`\n\n"

            f"Dados: NASA POWER"
        )

        await ctx.send(mensagem)

        # Lista as duas mudanças analisadas
        mudancas = [
            ("Temperatura média", diferenca_media),
            ("Temperatura máxima", diferenca_maxima)
        ]

        # Organiza da maior para a menor diferença
        mudancas.sort(key=lambda x: x[1], reverse=True)

        # Identifica as duas mudanças mais excessivas
        primeira = mudancas[0]
        segunda = mudancas[1]

        # Recomendações para a primeira mudança
        if primeira[0] == "Temperatura média" and primeira[1] > 0:

            await ctx.send(
                "⚠️ **Principal aumento identificado: Temperatura média**\n\n"
                "🌳 Como ajudar a prevenir seu aumento:\n"
                "• Preservar florestas e combater o desmatamento.\n"
                "• Plantar árvores e recuperar áreas degradadas.\n"
                "• Priorizar energias renováveis, como solar e eólica.\n"
                "• Reduzir o consumo de combustíveis fósseis."
            )

        elif primeira[0] == "Temperatura máxima" and primeira[1] > 0:

            await ctx.send(
                "⚠️ **Principal aumento identificado: Temperatura máxima**\n\n"
                "🌳 Como ajudar a prevenir seu aumento:\n"
                "• Aumentar a arborização das cidades.\n"
                "• Preservar áreas verdes e florestas.\n"
                "• Reduzir a emissão de gases do efeito estufa.\n"
                "• Incentivar o uso de transportes coletivos."
            )

        # Recomendações para a segunda mudança
        if segunda[0] == "Temperatura média" and segunda[1] > 0:

            await ctx.send(
                "🌡️ **Segundo aumento identificado: Temperatura média**\n\n"
                "🌱 Outras formas de ajudar:\n"
                "• Economizar energia elétrica.\n"
                "• Reduzir o desperdício de alimentos.\n"
                "• Consumir produtos de forma consciente."
            )

        elif segunda[0] == "Temperatura máxima" and segunda[1] > 0:

            await ctx.send(
                "🌡️ **Segundo aumento identificado: Temperatura máxima**\n\n"
                "🌱 Outras formas de ajudar:\n"
                "• Diminuir a poluição dos veículos.\n"
                "• Ampliar a quantidade de parques e jardins.\n"
                "• Incentivar construções mais sustentáveis."
            )

        # Caso não exista aumento de temperatura
        if primeira[1] <= 0 and segunda[1] <= 0:

            await ctx.send(
                "✅ Não foi identificado aumento nas temperaturas "
                "médias analisadas entre 2030 e 2031."
            )

    except requests.exceptions.RequestException:
        await ctx.send(
            "❌ Não foi possível acessar a NASA POWER."
        )

    except (KeyError, ZeroDivisionError):
        await ctx.send(
            "❌ Não foi possível interpretar os dados "
            "retornados pela API."
        )


# Inicia o bot
bot.run("SEU_TOKEN_DO_DISCORD")
