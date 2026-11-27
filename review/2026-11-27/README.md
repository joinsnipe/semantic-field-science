# Comprobación de los cálculos del Observatorio de Fragilidad Sistémica

**Revisión documental del 27 de noviembre de 2026.** Este apéndice permite verificar qué resultados se obtienen de los coeficientes publicados en febrero y marzo. La reconstrucción usa la matriz impresa en el informe y las puntuaciones históricas del panel. [Artículo original de febrero](https://github.com/joinsnipe/semantic-field-science/blob/b988c1b41ef88e91610f04451d78a100cef233bb/public/docs/Burbuja_Sintetica_Caso_Estudio.md) · [Versión de marzo](https://github.com/joinsnipe/semantic-field-science/tree/d753902047db042e722f1b44a37ec28a50f40f34)

## Cómo repetir el cálculo

Ejecute `python3 reproduce.py` en esta carpeta. En Windows puede usar `py -3 reproduce.py`. El programa usa la biblioteca estándar de Python, procesa fracciones exactas para la matriz y redondea los porcentajes al mostrarlos. La reproducción funciona sin conexión.

## Dos preguntas sobre la misma matriz

El estado inicial es S1′ en el mes cero. Los siete estados son S0, S1, S1′, S2, S3, S4 y S5. Un paso representa un mes. S3+ incluye S3, S4 y S5, incluso cuando una trayectoria llega directamente a S4 o S5. Cada fila suma uno y S5 es absorbente. [Matriz mensual, §2.3](https://github.com/joinsnipe/semantic-field-science/blob/b988c1b41ef88e91610f04451d78a100cef233bb/public/docs/Burbuja_Sintetica_Caso_Estudio.md#L204-L217)

1. **¿Se llegó a S3+ antes de terminar el mes indicado, incluido ese mes?** Se propaga la probabilidad que sigue fuera de S3+, usando las cuatro primeras filas y columnas. Al restarla de uno se obtiene la probabilidad acumulada de primera entrada. Una trayectoria que haya entrado se cuenta aunque salga después.
2. **¿Dónde está el sistema al acabar ese mes?** Se propaga la distribución por los siete estados y se suman las probabilidades de S3, S4 y S5. Esta ocupación puede disminuir cuando las trayectorias abandonan S3 o S4.

| Mes | Ha visitado S3+ | Está en S3+ | Está en S5 |
| ---: | ---: | ---: | ---: |
| 2 | 36,2000 % | 33,4000 % | 2,6400 % |
| 3 | 51,2925 % | 40,9815 % | 4,6657 % |
| 6 | 72,7190 % | 40,3090 % | 10,3299 % |
| 12 | 85,7436 % | 40,1250 % | 18,7009 % |
| 24 | 94,6896 % | 47,7038 % | 31,2642 % |

La mediana publicada de tres meses sí se obtiene para la primera visita a S3+. El acumulado pasa del 36,2 % en el mes dos al 51,2925 % en el tres. A doce meses el resumen histórico comunica 72,7 % para la primera entrada y la matriz impresa da 85,7436 %. A veinticuatro meses comunica 3.911 trayectorias en S5 de 10.000 simuladas (39,11 %), frente a una probabilidad exacta de 31,2642 %. El informe rotula la matriz con α = 0,75 y explica que los cálculos internos usaron 0,776. El material examinado no permite reconstruir una segunda matriz ni determinar la causa de las diferencias. [Resumen y definición](https://github.com/joinsnipe/semantic-field-science/blob/b988c1b41ef88e91610f04451d78a100cef233bb/public/docs/Burbuja_Sintetica_Caso_Estudio.md#L15-L34) · [Resultados por horizonte](https://github.com/joinsnipe/semantic-field-science/blob/b988c1b41ef88e91610f04451d78a100cef233bb/public/docs/Burbuja_Sintetica_Caso_Estudio.md#L252-L292) · [Aclaración sobre α](https://github.com/joinsnipe/semantic-field-science/blob/b988c1b41ef88e91610f04451d78a100cef233bb/public/docs/Burbuja_Sintetica_Caso_Estudio.md#L360-L380)

La ficha web histórica atribuye el 72,7 % a S2+ en doce meses, mientras que el resumen del informe lo atribuye a S3+. Como los dos umbrales representan sucesos distintos, se conservan ambas versiones con esta aclaración. [Ficha histórica del caso](https://github.com/joinsnipe/semantic-field-science/blob/d753902047db042e722f1b44a37ec28a50f40f34/src/app/observatory/casestudy/page.tsx)

## Diez indicadores y una transformación logística

Los pesos de los diez indicadores suman 100 %. Expresando el promedio ponderado como fracción entre cero y uno, la transformación histórica es `α = 1 / (1 + exp(−5 × (promedio − 0,50)))`. [Pesos y transformación](https://github.com/joinsnipe/semantic-field-science/blob/b988c1b41ef88e91610f04451d78a100cef233bb/public/docs/Burbuja_Sintetica_Caso_Estudio.md#L366-L408)

| Serie | Promedio comunicado | Promedio recalculado | α comunicado | α desde valores y pesos |
| --- | ---: | ---: | ---: | ---: |
| Base de febrero | 74,8 % | 76,62 % | 0,776 | 0,791006 |
| 11 de marzo | 80,5 % | 80,51 % | 0,821 | 0,821347 |

En marzo ambos valores concuerdan al redondeo publicado. En febrero la logística aplicada al promedio comunicado de 74,8 % sí da aproximadamente 0,776. La diferencia aparece antes de esa transformación al reconstruir el promedio con las diez entradas y sus pesos. Se comprobaron los puntajes agregados transcritos en el código. Validar cada indicador económico requeriría sus observaciones primarias, fecha de disponibilidad y transformaciones. [Valores anteriores a la actualización](https://github.com/joinsnipe/semantic-field-science/blob/04b078c05bdb1a2272c5319226afbd7a2b2f980f/src/lib/observatory-data.ts#L109-L209) · [Valores de marzo](https://github.com/joinsnipe/semantic-field-science/blob/d753902047db042e722f1b44a37ec28a50f40f34/src/lib/observatory-data.ts#L135-L241)

## Qué se puede contrastar después de mayo

El informe ubicaba una ventana central del 3 al 7 de mayo de 2026. La ficha metodológica describe S2 con varios rasgos y cita VIX mayor de 30. FRED publica los cierres diarios del VIX de Cboe. En las cuatro sesiones de esa ventana, el 4, 5, 6 y 7 de mayo, fueron respectivamente 18,29, 17,38, 17,39 y 17,08. Ningún cierre alcanzó 30. Esta comprobación examina un indicador y una frecuencia. Determinar S2 en su conjunto exigiría criterios operativos para los fallos múltiples y el contagio, además de los datos correspondientes. Una sola ventana tampoco establece si unas probabilidades están bien calibradas. [Ventana histórica](https://github.com/joinsnipe/semantic-field-science/blob/b988c1b41ef88e91610f04451d78a100cef233bb/public/docs/Burbuja_Sintetica_Caso_Estudio.md#L15-L34) · [Descripción de S2](https://github.com/joinsnipe/semantic-field-science/blob/d753902047db042e722f1b44a37ec28a50f40f34/src/app/observatory/methodology/page.tsx#L85-L99) · [FRED, VIXCLS, cierres diarios](https://fred.stlouisfed.org/data/VIXCLS)

El código describe la serie de marzo como estimación proporcional y conserva dos tablas de horizontes con valores fijos. El archivo permite conocer qué se mostraba en aquella fecha. Reproducir la simulación histórica concreta requeriría su matriz efectiva, la implementación y la configuración de ejecución. [Series del observatorio](https://github.com/joinsnipe/semantic-field-science/blob/d753902047db042e722f1b44a37ec28a50f40f34/src/lib/observatory-data.ts#L259-L279)
