"""Herramienta de cálculo de funciones de oferta y demanda.

Este script solicita datos de dos puntos para las curvas de demanda y oferta de un bien y
calcula las ecuaciones lineales correspondientes. Posteriormente determina el precio y la
cantidad de equilibrio resolviendo la igualdad entre ambas funciones.
"""
from __future__ import annotations

from dataclasses import dataclass

def solicitar_par(pregunta: str) -> tuple[float, float]:
    """Solicita un par ordenado (precio, cantidad) al usuario.

    Args:
        pregunta: Mensaje que se mostrará al pedir el par.

    Returns:
        Una tupla con los valores de precio y cantidad convertidos a `float`.
    """
    while True:
        try:
            entrada = input(pregunta).strip()
            precio_str, cantidad_str = map(str.strip, entrada.split(","))
            precio = float(precio_str)
            cantidad = float(cantidad_str)
            return precio, cantidad
        except ValueError:
            print(
                "Entrada inválida. Introduce los valores como 'precio,cantidad' sin comillas."
            )


@dataclass
class FuncionLineal:
    pendiente: float
    intercepto: float

    @classmethod
    def desde_puntos(cls, punto1: tuple[float, float], punto2: tuple[float, float]) -> "FuncionLineal":
        """Construye la función lineal a partir de dos puntos (precio, cantidad)."""
        (p1, q1), (p2, q2) = punto1, punto2
        if p1 == p2:
            raise ValueError("Los precios de los dos puntos no pueden ser iguales.")
        pendiente = (q2 - q1) / (p2 - p1)
        intercepto = q1 - pendiente * p1
        return cls(pendiente, intercepto)

    def evaluar(self, precio: float) -> float:
        return self.pendiente * precio + self.intercepto

    def representar(self) -> str:
        pendiente = self.pendiente
        intercepto = self.intercepto
        signos = (
            " + " if intercepto >= 0 else " - "
        )
        return f"Q = {pendiente:.4f} * P{signos}{abs(intercepto):.4f}"


def calcular_equilibrio(demanda: FuncionLineal, oferta: FuncionLineal) -> tuple[float, float]:
    """Calcula el precio y la cantidad de equilibrio."""
    diferencia_pendientes = demanda.pendiente - oferta.pendiente
    if diferencia_pendientes == 0:
        raise ValueError(
            "No es posible calcular el equilibrio porque las pendientes de demanda y oferta son iguales."
        )
    precio = (oferta.intercepto - demanda.intercepto) / diferencia_pendientes
    cantidad = demanda.evaluar(precio)
    return precio, cantidad


def main() -> None:
    bien = input("Introduce el nombre del bien [A]: ").strip() or "[A]"

    print("\nIngresa dos puntos (precio,cantidad) para la función de demanda del bien.")
    punto_demanda_1 = solicitar_par("Punto 1 demanda (precio,cantidad): ")
    punto_demanda_2 = solicitar_par("Punto 2 demanda (precio,cantidad): ")

    print("\nIngresa dos puntos (precio,cantidad) para la función de oferta del bien.")
    punto_oferta_1 = solicitar_par("Punto 1 oferta (precio,cantidad): ")
    punto_oferta_2 = solicitar_par("Punto 2 oferta (precio,cantidad): ")

    try:
        funcion_demanda = FuncionLineal.desde_puntos(punto_demanda_1, punto_demanda_2)
        funcion_oferta = FuncionLineal.desde_puntos(punto_oferta_1, punto_oferta_2)
        precio_equilibrio, cantidad_equilibrio = calcular_equilibrio(funcion_demanda, funcion_oferta)
    except ValueError as error:
        print(f"Error: {error}")
        return

    print(f"\nFunción de demanda estimada para {bien}: {funcion_demanda.representar()}")
    print(f"Función de oferta estimada para {bien}: {funcion_oferta.representar()}")
    print(
        f"\nEl precio de equilibrio del mercado es {precio_equilibrio:.4f} y la cantidad de equilibrio es {cantidad_equilibrio:.4f}."
    )


if __name__ == "__main__":
    main()
