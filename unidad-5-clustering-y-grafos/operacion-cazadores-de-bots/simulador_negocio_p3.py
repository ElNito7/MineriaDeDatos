import pandas as pd
import networkx as nx

def simular_intervencion(
    cuentas_a_suspender,
    infraestructura_a_bloquear,
    path_perfiles="perfiles_p3.csv",
    path_interacciones="interacciones_p3.csv"
):
    """
    Simulador Oficial de Decisiones de Negocio - Etapa 3.
    Restricción presupuestaria de Legal:
      - Máximo 10 cuentas suspendidas directamente.
      - Máximo 3 nodos de infraestructura bloqueados (IPs y/o payment_hash).
      - CERO tolerancia a falsos positivos sobre usuarios VIP orgánicos.
    """
    print("=" * 68)
    print("💼 SIMULADOR DE IMPACTO DE NEGOCIO - ETAPA 3 (PRESUPUESTO LEGAL)")
    print("=" * 68)

    cuentas_set = set(str(c).strip().upper() for c in cuentas_a_suspender)
    infra_set = set(str(x).strip() for x in infraestructura_a_bloquear)

    # 1. Validar presupuesto
    if len(cuentas_set) > 10:
        raise ValueError(f"❌ Presupuesto excedido: Legal solo autoriza máximo 10 cuentas (enviaste {len(cuentas_set)}).")
    if len(infra_set) > 3:
        raise ValueError(f"❌ Presupuesto excedido: Legal solo autoriza máximo 3 nodos de infraestructura (enviaste {len(infra_set)}).")

    df_p = pd.read_csv(path_perfiles)
    df_i = pd.read_csv(path_interacciones)

    # 2. Identificar cuentas neutralizadas por suspensión directa + bloqueo de IP/Tarjeta
    neutralizadas_directas = set(df_p[df_p["user_id"].isin(cuentas_set)]["user_id"])
    neutralizadas_ip = set(df_p[df_p["last_ip"].isin(infra_set)]["user_id"])
    neutralizadas_card = set(df_p[(df_p["payment_hash"] != "SIN_TARJETA") & (df_p["payment_hash"].isin(infra_set))]["user_id"])

    total_neutralizadas = neutralizadas_directas | neutralizadas_ip | neutralizadas_card

    # 3. Revisar daños colaterales a VIPs reales
    vips_afectados = df_p[(df_p["user_id"].isin(total_neutralizadas)) & (df_p["es_vip_comunidad"] == 1)]["user_id"].tolist()

    # Revisar usuarios con IP única (posible daño colateral a orgánicos inocentes)
    ip_counts = df_p["last_ip"].value_counts()
    posibles_inocentes = df_p[
        (df_p["user_id"].isin(total_neutralizadas)) &
        (df_p["last_ip"].map(ip_counts) <= 2) &
        (df_p["payment_hash"] == "SIN_TARJETA")
    ]["user_id"].tolist()

    # 4. Calcular impacto topológico en la red social (fragmentación de flujo)
    G_antes = nx.from_pandas_edgelist(df_i, source="origen", target="destino", create_using=nx.DiGraph())
    aristas_antes = G_antes.number_of_edges()

    G_despues = G_antes.copy()
    G_despues.remove_nodes_from(total_neutralizadas)
    aristas_despues = G_despues.number_of_edges()
    aristas_cortadas = aristas_antes - aristas_despues

    # Tráfico desde nodos con infraestructura compartida (>=5 usuarios en misma IP)
    nodos_infra_masiva = set(df_p[df_p["last_ip"].map(ip_counts) >= 5]["user_id"])
    aristas_maliciosas_antes = sum(1 for u, v in G_antes.edges() if u in nodos_infra_masiva or v in nodos_infra_masiva)
    aristas_maliciosas_despues = sum(1 for u, v in G_despues.edges() if u in nodos_infra_masiva or v in nodos_infra_masiva)
    pct_desinfo_bloqueada = (
        100.0 * (aristas_maliciosas_antes - aristas_maliciosas_despues) / aristas_maliciosas_antes
        if aristas_maliciosas_antes > 0 else 0.0
    )

    print(f"📋 Presupuesto usado            : {len(cuentas_set)}/10 cuentas | {len(infra_set)}/3 infraestructura")
    print(f"🎯 Cuentas neutralizadas totales: {len(total_neutralizadas)} (Directas: {len(neutralizadas_directas)}, IP: {len(neutralizadas_ip)}, Tarjeta: {len(neutralizadas_card)})")
    print(f"✂️  Aristas sociales cortadas    : {aristas_cortadas} de {aristas_antes}")
    print(f"🛡️  Flujo de granja neutralizado : {pct_desinfo_bloqueada:.1f}%")
    print(f"👑 VIPs reales afectados        : {len(vips_afectados)} {vips_afectados if vips_afectados else '(¡Cero daños colaterales VIP!)'}")
    print(f"⚠️  Posibles orgánicos afectados : {len(posibles_inocentes)}")

    if len(vips_afectados) > 0:
        print("\n🔴 VEREDICTO LEGAL: INTERVENCIÓN RECHAZADA. Afectaste a usuarios VIP de la comunidad.")
    elif pct_desinfo_bloqueada >= 95.0 and len(posibles_inocentes) == 0:
        print("\n🟢 VEREDICTO EJECUTIVO: ¡INTERVENCIÓN QUIRÚRGICA ÓPTIMA! Red criminal neutralizada sin daños colaterales.")
    elif pct_desinfo_bloqueada >= 70.0:
        print("\n🟡 VEREDICTO EJECUTIVO: Buen impacto, pero aún queda infraestructura activa. Revisa tus 3 bloqueos.")
    else:
        print("\n🟠 VEREDICTO EJECUTIVO: Impacto bajo. Prioriza nodos de alta centralidad e infraestructura compartida.")
    print("=" * 68)
    return {
        "neutralizadas": len(total_neutralizadas),
        "pct_desinfo_bloqueada": round(pct_desinfo_bloqueada, 2),
        "vips_afectados": len(vips_afectados),
        "posibles_inocentes": len(posibles_inocentes)
    }
