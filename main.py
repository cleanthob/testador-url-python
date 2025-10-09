import csv
import urllib.request
import re
import time


def verificar_url_valida(url):
    url_regex = re.compile(
        r"^(?:http)s?://"  # http:// ou https://
        r"(?:[A-Za-z0-9\-._~%!$&\'()*+,;=]+@)?"  # usuário (opcional)
        r"(?:(?:[A-Za-z0-9-]{1,63}\.)+[A-Za-z]{2,63}|"  # domínio (ex: exemplo.com)
        r"\d{1,3}(?:\.\d{1,3}){3}|"  # ou IPv4
        r"\[?[A-F0-9]*:[A-F0-9:]+\]?)"  # ou IPv6 entre colchetes (simplificado)
        r"(?::\d{2,5})?"  # porta (opcional)
        r"(?:[/?#][^\s]*)?$",  # caminho, query, fragment (opcionais)
        re.IGNORECASE,
    )

    return bool(url_regex.match(url.strip()))


def salvar_csv_com_resultado_verificao_url(resultados, arquivo_csv):
    with open(arquivo_csv, "w", newline="", encoding="utf8") as csvfile:
        campos = ["URL", "Status code", "Resultado", "Tempo de resposta (s)"]
        writer = csv.DictWriter(csvfile, fieldnames=campos)
        writer.writeheader()
        for resultado in resultados:
            writer.writerow(resultado)


def verificar_status_url(url):
    url = url.strip()

    inicio = time.time()
    try:
        response = urllib.request.urlopen(url)
        status_code = response.getcode()
    except urllib.error.HTTPError as e:  # erros HTTP (404, 500, etc)
        status_code = e.code
    except urllib.error.URLError as e:  # problemas de conexão, DNS, etc
        status_code = None
    fim = time.time()

    tempo_resposta = str(round(fim - inicio, 2)).replace(".", ",")

    if status_code == 200:
        resultado = "OK"
    elif status_code == 404:
        resultado = "Não Encontrado"
    elif status_code == 500:
        resultado = "Erro no Servidor"
    else:
        resultado = "Outro status"

    print(f"{url} - {status_code} - {resultado} - {tempo_resposta}s")
    return {
        "URL": url,
        "Status code": status_code,
        "Resultado": resultado,
        "Tempo de resposta (s)": tempo_resposta,
    }


def ler_arquivo_txt(txt):
    resultados = []
    with open(txt, "r", encoding="utf8") as arquivo:
        for url in arquivo:
            if verificar_url_valida(url):
                resultado = verificar_status_url(url)
                resultados.append(resultado)
            else:
                print(f"URL inválida: {url.strip()}")
    salvar_csv_com_resultado_verificao_url(resultados, "resultado_urls.csv")


ler_arquivo_txt("urls.txt")
