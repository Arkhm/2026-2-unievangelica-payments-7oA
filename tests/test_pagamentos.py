import pytest
from app.pagamentos import (
    calcular_desconto,
    aplicar_juros_atraso,
    validar_metodo_pagamento,
    processar_reembolso
)

def test_calcular_desconto():
    # Arrange
    valor = 100
    percentual = 10

    # Act
    resultado = calcular_desconto(valor, percentual)

    # Assert
    assert resultado == 90

def test_aplicar_juros_atraso():
    # Arrange
    valor_pago = 100
    dias_atraso = 5
    dias_ok = 0

    # Act
    resultado_com_atraso = aplicar_juros_atraso(valor_pago, dias_atraso)
    resultado_sem_atraso = aplicar_juros_atraso(valor_pago, dias_ok)

    # Assert
    # Juros simples de 1% ao dia: 100 + (100 * 0.01 * 5) = 105.0
    assert resultado_com_atraso == 105.0
    assert resultado_sem_atraso == 100.0

def test_validar_metodo_pagamento():
    # Arrange
    metodos_validos = ["pix", "cartao_credito", "cartao_debito", "boleto"]
    metodos_invalidos = ["cheque", "criptomoeda", "dinheiro", "transferencia"]

    # Act
    resultados_validos = [validar_metodo_pagamento(m) for m in metodos_validos]
    resultados_invalidos = [validar_metodo_pagamento(m) for m in metodos_invalidos]

    # Assert
    for i, metodo in enumerate(metodos_validos):
        assert resultados_validos[i] is True, f"'{metodo}' deveria ser aceito"

    for i, metodo in enumerate(metodos_invalidos):
        assert resultados_invalidos[i] is False, f"'{metodo}' deveria ser rejeitado"

def test_processar_reembolso():
    # Arrange
    valor_pago = 200
    valor_reembolso_exato = 200      # Caso de Valor Limite
    valor_reembolso_estouro = 201    # Caso de Valor Limite (estoura em R$ 1.00)

    # Act
    resultado_exato = processar_reembolso(valor_pago, valor_reembolso_exato)
    resultado_estouro = processar_reembolso(valor_pago, valor_reembolso_estouro)

    # Assert
    assert resultado_exato == 0      # Reembolso exato: saldo restante = 0  // Caso de Valor Limite
    assert resultado_estouro == -1   # Reembolso irregular: devolução negada // Caso de Valor Limite
