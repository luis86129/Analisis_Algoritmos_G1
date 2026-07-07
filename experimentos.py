import time
import statistics
import pandas as pd
import matplotlib.pyplot as plt

from algoritmos import (
    bit_reversal_permutation,
    bit_reversal_permutation_fast
)


def medir_tiempo(funcion, k, repeticiones=30):

    tiempos = []

    for _ in range(repeticiones):

        A = list(range(1 << k))

        inicio = time.perf_counter()

        funcion(A, k)

        fin = time.perf_counter()

        tiempos.append(fin - inicio)

    return {
        "promedio": statistics.mean(tiempos),
        "minimo": min(tiempos),
        "maximo": max(tiempos),
        "desviacion": statistics.stdev(tiempos)
    }


def main():

    # Tres tamaños de entrada
    ks = [10, 15, 18]

    resultados = []

    for k in ks:

        n = 1 << k

        print(f"\nProbando n = {n}")

        lento = medir_tiempo(
            bit_reversal_permutation,
            k
        )

        rapido = medir_tiempo(
            bit_reversal_permutation_fast,
            k
        )

        resultados.append({
            "k": k,
            "n": n,

            "Lento Promedio (s)": lento["promedio"],
            "Lento Min (s)": lento["minimo"],
            "Lento Max (s)": lento["maximo"],

            "Rápido Promedio (s)": rapido["promedio"],
            "Rápido Min (s)": rapido["minimo"],
            "Rápido Max (s)": rapido["maximo"],
        })

    df = pd.DataFrame(resultados)

    print(df)

    # Guardar Excel
    df.to_excel("datos.xlsx", index=False)

    # -------------------------------
    # Gráfica
    # -------------------------------

    plt.figure(figsize=(8,5))

    plt.plot(
        df["n"],
        df["Lento Promedio (s)"],
        marker="o",
        label="O(n log n)"
    )

    plt.plot(
        df["n"],
        df["Rápido Promedio (s)"],
        marker="s",
        label="O(n)"
    )

    plt.xscale("log", base=2)

    plt.xlabel("Tamaño de entrada (n)")
    plt.ylabel("Tiempo promedio (segundos)")
    plt.title("Bit-Reversal Permutation")

    plt.grid(True)

    plt.legend()

    plt.savefig("grafica_1.png", dpi=300)

    plt.show()


if __name__ == "__main__":
    main()