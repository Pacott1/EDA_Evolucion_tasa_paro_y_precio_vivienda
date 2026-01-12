README - EDA_Evolucion de la tasa de paro y precio de viviendo en la última década


Introducción


En este proyecto se analiza la evolución de la tasa de paro y del precio de la vivienda en España entre los años 2014 y 2024, con el objetivo de estudiar la relación existente entre ambas variables y evaluar cómo han evolucionado a lo largo del tiempo.

El análisis busca identificar si existe una conexión entre el comportamiento del mercado laboral y el mercado inmobiliario, así como extraer conclusiones sobre la rentabilidad de comprar o alquilar una vivienda en función del contexto temporal y económico.

Este estudio surge del interés por comprender mejor dos de los principales problemas socioeconómicos actuales y detectar posibles patrones que ayuden a interpretar su evolución conjunta.

Preguntas de análisis abordadas

El proyecto se estructura en torno a las siguientes cuestiones:
- ¿Cómo ha evolucionado el precio de la vivienda en los últimos años por comunidad autónoma?
- ¿Cómo ha evolucionado la tasa de paro entre 2014 y 2024 por comunidad autónoma?
    - ¿Existe correlación entre:
        - la tasa de paro y el precio de la vivienda?
        - comprar frente a alquilar (qué opción resulta más rentable)?
        - la tasa de paro, el contexto político y el precio de la vivienda?
- ¿Qué comunidades autónomas presentan una evolución distinta al resto?
- ¿Cómo evoluciona la tasa de paro en función del nivel educativo?
- Para responder a estas preguntas se ha realizado un Análisis Exploratorio de Datos (EDA) apoyado en distintas técnicas estadísticas y visualizaciones.


Librerías utilizadas

Durante el desarrollo del proyecto se han empleado las siguientes librerías:
- funciones (librería propia, con visualizaciones de bootcampviztools proporcionada por The Bridge y nuestras funciones)
- pandas
- numpy
- matplotlib
- seaborn
- scipy



Estas herramientas han permitido limpiar, transformar, analizar y visualizar los datos, facilitando la correcta interpretación de los resultados obtenidos.


Estructura del repositorio:

La estructura del repositorio se organiza principalmente en la carpeta src, que contiene todos los elementos necesarios para el desarrollo del proyecto.

 [ ] src

Donde encontramos 3 subcarpetas: data, img, notebooks.

- data: 
Contiene todos los datos utilizados en el proyecto, incluyendo:
    - Archivos originales obtenidos desde las distintas fuentes (paro, vivienda y gobierno).
    - Datos intermedios tras los procesos de limpieza y transformación.
    - Datasets finales resultantes de la unión de las distintas fuentes, utilizados para el análisis exploratorio (EDA).
- img: 
Incluye todas las visualizaciones generadas durante el análisis, organizadas por preguntas de investigación o hipótesis.
Estas imágenes se utilizan tanto para el análisis como para la memoria y el apartado de anexos.
- notebooks: 
Contiene los notebooks utilizados durante el desarrollo del proyecto, organizados en dos subcarpetas:
    - limpieza_extraccion: notebooks dedicados a la extracción de datos desde fuentes externas y a los procesos de limpieza y preprocesado.
    - uniones: notebooks cuyo objetivo es la integración y unificación de los distintos datasets en un único conjunto de datos final para su análisis.


Instrucciones de reproducción


Para reproducir correctamente el proyecto, es necesario asegurarse de que todas las librerías utilizadas estén instaladas. En caso de no disponer de ellas, pueden instalarse ejecutando el siguiente comando en la terminal (Git Bash o similar):

pip install numpy matplotlib pandas seaborn scipy


Una vez instaladas las dependencias:


Ejecutar la primera celda del archivo principal, donde se cargan todas las librerías necesarias.


A continuación, ejecutar el resto del notebook utilizando la opción “Run All”, lo que permitirá reproducir el análisis completo de forma ordenada y sin pasos adicionales.



Principales conclusiones del proyecto: 

- En cuanto a la evolución paro-vivienda, el paro desciende de forma sostenida mientras los precios de compra y alquiler aumentan, mostrando dinámicas claramente inversas. Los valores autonómicos se mantienen sistemáticamente por encima de los nacionales, especialmente en el precio de compra, y el alquiler presenta mayor volatilidad. Además, 2020 actúa como un punto de inflexión debido al impacto del COVID, alterando temporalmente las tendencias de las tres series.

- A nivel autonómico, la correlación entre paro y vivienda es negativa pero débil, aunque estadísticamente significativa. La elevada dispersión indica que el paro explica solo una parte reducida de la variabilidad del precio. Esto refleja la influencia dominante de factores locales como renta, turismo, oferta de vivienda o densidad urbana, que introducen ruido y reducen la fuerza de la relación.

- A nivel nacional, la correlación es muy fuerte, negativa y casi lineal, con coeficientes entre –0.89 y –0.95. El p‑value prácticamente nulo confirma que la relación no es atribuible al azar. Esto demuestra que los ciclos macroeconómicos nacionales sincronizan de forma clara la evolución del desempleo y los precios de la vivienda, a diferencia de lo que ocurre en el ámbito autonómico.

- La relación entre precios de compra y alquiler es muy elevada tanto a nivel autonómico como nacional, con coeficientes cercanos a 0.90 y 0.97 respectivamente. Ambas variables evolucionan prácticamente en paralelo, lo que indica que responden a los mismos factores estructurales del mercado. Esta sincronía confirma que los mercados de compra y alquiler están estrechamente vinculados.

- El price‑to‑rent ratio desciende de 17–18 años a 12–13 años entre 2014 y 2024. Esto refleja que el alquiler ha aumentado más rápido que el precio de compra, incrementando la rentabilidad relativa de adquirir vivienda. En consecuencia, comprar se vuelve progresivamente más atractivo desde un punto de vista económico a lo largo del periodo analizado.

- Entre 2014 y 2025, la tasa de paro muestra una tendencia general descendente en la mayoría de las comunidades autónomas, lo que indica una mejora progresiva del mercado laboral a nivel nacional. Esta evolución queda respaldada tanto por el análisis temporal como por la correlación negativa entre el paro y los años.


- A pesar de esta mejora global, el análisis confirma la existencia de diferencias significativas entre comunidades autónomas. En este contexto, Ceuta y Melilla destacan claramente como casos atípicos, al mantener niveles de paro más elevados y una evolución menos alineada con la tendencia general del resto del país.


- Estas diferencias no solo se observan en el nivel total de desempleo, sino también en su comportamiento por género. En ambas comunidades, el paro femenino tiene un peso relevante en la evolución del desempleo, generando brechas persistentes respecto al paro masculino, especialmente pronunciadas en el caso de Ceuta.


- En conjunto, los resultados sugieren que Ceuta y Melilla presentan factores estructurales específicos que condicionan su mercado laboral, lo que justifica su análisis diferenciado dentro del estudio y refuerza la idea de que no siguen los patrones generales observados en el resto de comunidades autónomas.


- En cuanto al análisis por nivel educativo, los resultados muestran que la formación es un determinante estructural del desempleo en España. A lo largo del periodo analizado, las diferencias entre niveles educativos se mantienen estables en el tiempo.


- Aunque los niveles educativos más bajos presentan tasas de paro reducidas en los gráficos, este resultado debe interpretarse con cautela, ya que responde principalmente a una menor participación en el mercado laboral. Por el contrario, los niveles educativos intermedios concentran mayores tasas de paro, mientras que la educación superior se asocia de forma consistente con menores niveles de desempleo.


- En conjunto, el análisis confirma que el riesgo de desempleo disminuye a medida que aumenta el nivel educativo, reforzando el papel de la formación como un factor clave para la estabilidad laboral.

- El mercado de la vivienda en España muestra una tendencia claramente alcista, pero profundamente desigual a nivel territorial.
Entre 2014 y 2024, tanto el precio de compra como el de alquiler han aumentado de forma sostenida en prácticamente todas las comunidades autónomas. Sin embargo, este crecimiento no ha sido homogéneo. Comunidades como Madrid, Baleares, Cataluña y País Vasco se sitúan estructuralmente muy por encima de la media nacional. Los contrastes regionales son estadísticamente significativos, lo que confirma que no existe una única dinámica inmobiliaria nacional, sino múltiples mercados regionales con comportamientos propios.

- La tasa de paro presenta una mejora generalizada, pero persisten desigualdades estructurales entre territorios. El análisis temporal muestra una tendencia descendente clara del paro tanto a nivel nacional como autonómico. No obstante, comunidades como Ceuta y Melilla mantienen tasas persistentes elevadas. Esto sugiere que, pese a la mejora de la tasa del paro, existen territorios con problemas estructurales de empleo. 

- El nivel educativo es un factor determinante en el riesgo de desempleo. La tasa de paro varía de forma muy significativa según el nivel educativo. En conjunto, los datos confirman que la educación sigue siendo un determinante estructural del acceso al empleo en España.

- Existe una relación inversa entre el paro y los precios de la vivienda. El análisis conjunto del paro y los precios de compra y alquiler revela  una correlación negativa estadísticamente significativa: a medida que disminuye el paro, los precios de la vivienda tienden a aumentar. Sin embargo, esta relación es débil, lo que indica que el desempleo explica solo una parte de la variabilidad de los precios. Por tanto, una mejora del mercado laboral no garantiza automáticamente un mayor acceso a la vivienda. 

- El precio de compra y el alquiler están fuertemente interrelacionados y evolucionan de forma paralela. Los resultados muestran una correlación positiva clara entre el precio de compra y el precio del alquiler, tanto a nivel nacional como autonómico. Esto confirma que ambos mercados comparten factores estructurales comunes y que el encarecimiento de la vivienda en propiedad se traslada directamente al mercado de alquiler. 

AUTORES


Sandra García Moreno


Francisco de las Cuevas Valencia


Lucas Cavalcante Balaguer
