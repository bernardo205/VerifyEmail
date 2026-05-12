import re
import dns.resolver

# Lista reduzida de domínios de email descartável
DISPOSABLE_DOMAINS = {
    "mailinator.com", "10minutemail.com", "guerrillamail.com",
    "tempmail.com", "yopmail.com", "throwaway.email",
    "sharklasers.com", "trashmail.com", "temp-mail.org"
}

def validar_formato(email: str) -> bool:
    """Expressão regular simples para formato de email."""
    regex = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(regex, email) is not None

def obter_dominio(email: str) -> str:
    """Extrai a parte do domínio do email."""
    return email.split('@')[-1].lower()

def verificar_mx(dominio: str) -> bool:
    """Verifica se o domínio possui registos MX (pode receber emails)."""
    try:
        respostas = dns.resolver.resolve(dominio, 'MX')
        return len(respostas) > 0
    except Exception:
        return False

def verificar_email(email: str) -> dict:
    """Executa todas as verificações e devolve um dicionário com o resultado."""
    resultado = {"email": email}

    # 1. Formato
    formato_ok = validar_formato(email)
    resultado["is_valid_format"] = formato_ok

    if not formato_ok:
        # Se o formato é inválido, preenche o resto dos campos e termina
        resultado["has_mx_record"] = False
        resultado["is_disposable"] = False
        resultado["is_deliverable"] = False
        resultado["details"] = "Formato de email inválido"
        return resultado

    # 2. Verificar se domínio é descartável
    dominio = obter_dominio(email)
    is_disposable = dominio in DISPOSABLE_DOMAINS
    resultado["is_disposable"] = is_disposable

    # 3. Verificar registos MX
    has_mx = verificar_mx(dominio)
    resultado["has_mx_record"] = has_mx

    # 4. Conclusão
    if is_disposable:
        resultado["is_deliverable"] = False
        resultado["details"] = "Domínio de email descartável detectado"
    elif not has_mx:
        resultado["is_deliverable"] = False
        resultado["details"] = "Domínio não possui servidor de email (MX)"
    else:
        resultado["is_deliverable"] = True
        resultado["details"] = "Email parece válido e domínio preparado para receber emails"

    return resultado