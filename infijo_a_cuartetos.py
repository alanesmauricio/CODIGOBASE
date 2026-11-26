def infijo_a_postfijo(expresion):
    # La asignación tiene menor prioridad que los operadores aritméticos.
    precedencia = {'=': 0, '+': 1, '-': 1, '*': 2, '/': 2, '^': 3}
    asociatividad_derecha = '^='

    pila = []
    salida = []
    for token in expresion:
        if token.isalnum():
            salida.append(token)
        elif token == '(':
            pila.append(token)
        elif token == ')':
            while pila and pila[-1] != '(':
                salida.append(pila.pop())
            if not pila:
                raise ValueError("Hay un paréntesis de cierre sin apertura.")
            pila.pop()
        elif token in precedencia:
            while pila and pila[-1] != '(':
                prioridad_tope = precedencia[pila[-1]]
                prioridad_actual = precedencia[token]
                if prioridad_tope < prioridad_actual:
                    break
                if prioridad_tope == prioridad_actual and token in asociatividad_derecha:
                    break
                salida.append(pila.pop())
            pila.append(token)
        elif not token.isspace():
            raise ValueError("Símbolo no reconocido: " + token)

    while pila:
        operador = pila.pop()
        if operador == '(':
            raise ValueError("Hay un paréntesis de apertura sin cierre.")
        salida.append(operador)

    return "".join(salida)


def generar_cuartetos(postfijo):
    pila = []
    cuartetos = []
    numero = 1

    for token in "".join(postfijo.split()):
        if token.isalnum():
            pila.append(token)
        else:
            if token not in '+-*/^=' or len(pila) < 2:
                raise ValueError("Expresión postfija inválida.")

            # Sale primero el operando derecho y después el izquierdo.
            derecho = pila.pop()
            izquierdo = pila.pop()

            if token == '=':
                if len(izquierdo) != 1 or not izquierdo.isalpha():
                    raise ValueError("La asignación necesita una variable como destino.")
                cuartetos.append(('=', derecho, '-', izquierdo))
                pila.append(izquierdo)
            else:
                temporal = 'R' + str(numero)
                cuartetos.append((token, izquierdo, derecho, temporal))
                pila.append(temporal)
            numero = numero + 1

    if len(pila) != 1:
        raise ValueError("Expresión postfija inválida.")

    return cuartetos


if __name__ == "__main__":
    ejemplo = "X = A + B * C ^ D - E"
    resultado = infijo_a_postfijo(ejemplo)
    print("Infijo:", ejemplo)
    print("Postfijo:", resultado)

    # Generar e imprimir los cuartetos al final.
    cuartetos = generar_cuartetos(resultado)
    print("Total de cuartetos:", len(cuartetos))
    print("(Operador, Operando 1, Operando 2, Resultado)")
    for cuarteto in cuartetos:
        print(cuarteto)
