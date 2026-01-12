import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np


def pinta_distribucion_categoricas(df, columnas_categoricas, relativa=False, mostrar_valores=False):
    num_columnas = len(columnas_categoricas)
    num_filas = (num_columnas // 2) + (num_columnas % 2)

    fig, axes = plt.subplots(num_filas, 2, figsize=(15, 5 * num_filas))
    axes = axes.flatten() 

    for i, col in enumerate(columnas_categoricas):
        ax = axes[i]
        if relativa:
            total = df[col].value_counts().sum()
            serie = df[col].value_counts().apply(lambda x: x / total)
            sns.barplot(x=serie.index, y=serie, ax=ax, palette='viridis', hue = serie.index, legend = False)
            ax.set_ylabel('Frecuencia Relativa')
        else:
            serie = df[col].value_counts()
            sns.barplot(x=serie.index, y=serie, ax=ax, palette='viridis', hue = serie.index, legend = False)
            ax.set_ylabel('Frecuencia')

        ax.set_title(f'Distribución de {col}')
        ax.set_xlabel('')
        ax.tick_params(axis='x', rotation=45)

        if mostrar_valores:
            for p in ax.patches:
                height = p.get_height()
                ax.annotate(f'{height:.2f}', (p.get_x() + p.get_width() / 2., height), 
                            ha='center', va='center', xytext=(0, 9), textcoords='offset points')

    for j in range(i + 1, num_filas * 2):
        axes[j].axis('off')

    plt.tight_layout()
    plt.show()


def plot_categorical_relationship_fin(df, cat_col1, cat_col2, relative_freq=False, show_values=False, size_group = 5):
    # Prepara los datos
    count_data = df.groupby([cat_col1, cat_col2]).size().reset_index(name='count')
    total_counts = df[cat_col1].value_counts()
    
    # Convierte a frecuencias relativas si se solicita
    if relative_freq:
        count_data['count'] = count_data.apply(lambda x: x['count'] / total_counts[x[cat_col1]], axis=1)

    # Si hay más de size_group categorías en cat_col1, las divide en grupos de size_group
    unique_categories = df[cat_col1].unique()
    if len(unique_categories) > size_group:
        num_plots = int(np.ceil(len(unique_categories) / size_group))

        for i in range(num_plots):
            # Selecciona un subconjunto de categorías para cada gráfico
            categories_subset = unique_categories[i * size_group:(i + 1) * size_group]
            data_subset = count_data[count_data[cat_col1].isin(categories_subset)]

            # Crea el gráfico
            plt.figure(figsize=(10, 6))
            ax = sns.barplot(x=cat_col1, y='count', hue=cat_col2, data=data_subset, order=categories_subset)

            # Añade títulos y etiquetas
            plt.title(f'Relación entre {cat_col1} y {cat_col2} - Grupo {i + 1}')
            plt.xlabel(cat_col1)
            plt.ylabel('Frecuencia' if relative_freq else 'Conteo')
            plt.xticks(rotation=45)

            # Mostrar valores en el gráfico
            if show_values:
                for p in ax.patches:
                    ax.annotate(f'{p.get_height():.2f}', (p.get_x() + p.get_width() / 2., p.get_height()),
                                ha='center', va='center', fontsize=10, color='black', xytext=(0, size_group),
                                textcoords='offset points')

            # Muestra el gráfico
            plt.show()
    else:
        # Crea el gráfico para menos de size_group categorías
        plt.figure(figsize=(10, 6))
        ax = sns.barplot(x=cat_col1, y='count', hue=cat_col2, data=count_data)

        # Añade títulos y etiquetas
        plt.title(f'Relación entre {cat_col1} y {cat_col2}')
        plt.xlabel(cat_col1)
        plt.ylabel('Frecuencia' if relative_freq else 'Conteo')
        plt.xticks(rotation=45)

        # Mostrar valores en el gráfico
        if show_values:
            for p in ax.patches:
                ax.annotate(f'{p.get_height():.2f}', (p.get_x() + p.get_width() / 2., p.get_height()),
                            ha='center', va='center', fontsize=10, color='black', xytext=(0, size_group),
                            textcoords='offset points')

        # Muestra el gráfico
        plt.show()


def plot_categorical_numerical_relationship(df, categorical_col, numerical_col, show_values=False, measure='mean'):
    # Calcula la medida de tendencia central (mean o median)
    if measure == 'median':
        grouped_data = df.groupby(categorical_col)[numerical_col].median()
    else:
        # Por defecto, usa la media
        grouped_data = df.groupby(categorical_col)[numerical_col].mean()

    # Ordena los valores
    grouped_data = grouped_data.sort_values(ascending=False)

    # Si hay más de 5 categorías, las divide en grupos de 5
    if grouped_data.shape[0] > 5:
        unique_categories = grouped_data.index.unique()
        num_plots = int(np.ceil(len(unique_categories) / 5))

        for i in range(num_plots):
            # Selecciona un subconjunto de categorías para cada gráfico
            categories_subset = unique_categories[i * 5:(i + 1) * 5]
            data_subset = grouped_data.loc[categories_subset]

            # Crea el gráfico
            plt.figure(figsize=(10, 6))
            ax = sns.barplot(x=data_subset.index, y=data_subset.values)

            # Añade títulos y etiquetas
            plt.title(f'Relación entre {categorical_col} y {numerical_col} - Grupo {i + 1}')
            plt.xlabel(categorical_col)
            plt.ylabel(f'{measure.capitalize()} de {numerical_col}')
            plt.xticks(rotation=45)

            # Mostrar valores en el gráfico
            if show_values:
                for p in ax.patches:
                    ax.annotate(f'{p.get_height():.2f}', (p.get_x() + p.get_width() / 2., p.get_height()),
                                ha='center', va='center', fontsize=10, color='black', xytext=(0, 5),
                                textcoords='offset points')

            # Muestra el gráfico
            plt.show()
    else:
        # Crea el gráfico para menos de 5 categorías
        plt.figure(figsize=(10, 6))
        ax = sns.barplot(x=grouped_data.index, y=grouped_data.values)

        # Añade títulos y etiquetas
        plt.title(f'Relación entre {categorical_col} y {numerical_col}')
        plt.xlabel(categorical_col)
        plt.ylabel(f'{measure.capitalize()} de {numerical_col}')
        plt.xticks(rotation=45)

        # Mostrar valores en el gráfico
        if show_values:
            for p in ax.patches:
                ax.annotate(f'{p.get_height():.2f}', (p.get_x() + p.get_width() / 2., p.get_height()),
                            ha='center', va='center', fontsize=10, color='black', xytext=(0, 5),
                            textcoords='offset points')

        # Muestra el gráfico
        plt.show()


def plot_combined_graphs(df, columns, whisker_width=1.5, bins = None):
    num_cols = len(columns)
    if num_cols:
        
        fig, axes = plt.subplots(num_cols, 2, figsize=(12, 5 * num_cols))
        print(axes.shape)

        for i, column in enumerate(columns):
            if df[column].dtype in ['int64', 'float64']:
                # Histograma y KDE
                sns.histplot(df[column], kde=True, ax=axes[i,0] if num_cols > 1 else axes[0], bins= "auto" if not bins else bins)
                if num_cols > 1:
                    axes[i,0].set_title(f'Histograma y KDE de {column}')
                else:
                    axes[0].set_title(f'Histograma y KDE de {column}')

                # Boxplot
                sns.boxplot(x=df[column], ax=axes[i,1] if num_cols > 1 else axes[1], whis=whisker_width)
                if num_cols > 1:
                    axes[i,1].set_title(f'Boxplot de {column}')
                else:
                    axes[1].set_title(f'Boxplot de {column}')

        plt.tight_layout()
        plt.show()

def plot_grouped_boxplots(df, cat_col, num_col):
    unique_cats = df[cat_col].unique()
    num_cats = len(unique_cats)
    group_size = 5

    for i in range(0, num_cats, group_size):
        subset_cats = unique_cats[i:i+group_size]
        subset_df = df[df[cat_col].isin(subset_cats)]
        
        plt.figure(figsize=(10, 6))
        sns.boxplot(x=cat_col, y=num_col, data=subset_df)
        plt.title(f'Boxplots of {num_col} for {cat_col} (Group {i//group_size + 1})')
        plt.xticks(rotation=45)
        plt.show()

def plot_multiple_boxplots(df, columns, dim_matriz_visual = 2):
    num_cols = len(columns)
    num_rows = num_cols // dim_matriz_visual + num_cols % dim_matriz_visual
    fig, axes = plt.subplots(num_rows, dim_matriz_visual, figsize=(12, 6 * num_rows))
    axes = axes.flatten()

    for i, column in enumerate(columns):
        if df[column].dtype in ['int64', 'float64']:
            sns.boxplot(data=df, x=column, ax=axes[i])
            axes[i].set_title(column)

    # Ocultar ejes vacíos
    for j in range(i+1, num_rows * 2):
        axes[j].axis('off')

    plt.tight_layout()
    plt.show()

def plot_grouped_histograms(df, cat_col, num_col, group_size):
    unique_cats = df[cat_col].unique()
    num_cats = len(unique_cats)

    for i in range(0, num_cats, group_size):
        subset_cats = unique_cats[i:i+group_size]
        subset_df = df[df[cat_col].isin(subset_cats)]
        
        plt.figure(figsize=(10, 6))
        for cat in subset_cats:
            sns.histplot(subset_df[subset_df[cat_col] == cat][num_col], kde=True, label=str(cat))
        
        plt.title(f'Histograms of {num_col} for {cat_col} (Group {i//group_size + 1})')
        plt.xlabel(num_col)
        plt.ylabel('Frequency')
        plt.legend()
        plt.show()



def grafico_dispersion_con_correlacion(df, columna_x, columna_y, tamano_puntos=50, mostrar_correlacion=False):
    """
    Crea un diagrama de dispersión entre dos columnas y opcionalmente muestra la correlación.

    Args:
    df (pandas.DataFrame): DataFrame que contiene los datos.
    columna_x (str): Nombre de la columna para el eje X.
    columna_y (str): Nombre de la columna para el eje Y.
    tamano_puntos (int, opcional): Tamaño de los puntos en el gráfico. Por defecto es 50.
    mostrar_correlacion (bool, opcional): Si es True, muestra la correlación en el gráfico. Por defecto es False.
    """

    plt.figure(figsize=(10, 6))
    sns.scatterplot(data=df, x=columna_x, y=columna_y, s=tamano_puntos)

    if mostrar_correlacion:
        correlacion = df[[columna_x, columna_y]].corr().iloc[0, 1]
        plt.title(f'Diagrama de Dispersión con Correlación: {correlacion:.2f}')
    else:
        plt.title('Diagrama de Dispersión')

    plt.xlabel(columna_x)
    plt.ylabel(columna_y)
    plt.grid(True)
    plt.show()


def bubble_plot(df, col_x, col_y, col_size, scale = 1000):
    """
    Crea un scatter plot usando dos columnas para los ejes X e Y,
    y una tercera columna para determinar el tamaño de los puntos.

    Args:
    df (pd.DataFrame): DataFrame de pandas.
    col_x (str): Nombre de la columna para el eje X.
    col_y (str): Nombre de la columna para el eje Y.
    col_size (str): Nombre de la columna para determinar el tamaño de los puntos.
    """

    # Asegúrate de que los valores de tamaño sean positivos
    sizes = (df[col_size] - df[col_size].min() + 1)/scale

    plt.scatter(df[col_x], df[col_y], s=sizes)
    plt.xlabel(col_x)
    plt.ylabel(col_y)
    plt.title(f'Burbujas de {col_x} vs {col_y} con Tamaño basado en {col_size}')
    plt.show()


def plot_histo_den(df, columns):
    num_cols = len(columns)
    num_rows = num_cols // 2 + num_cols % 2
    fig, axes = plt.subplots(num_rows, 2, figsize=(12, 6 * num_rows))
    axes = axes.flatten()

    for i, column in enumerate(columns):
        if df[column].dtype in ['int64', 'float64']:
            sns.histplot(df[column], kde=True, ax=axes[i])
            axes[i].set_title(f'Histograma y KDE de {column}')

    # Ocultar ejes vacíos
    for j in range(i + 1, num_rows * 2):
        axes[j].axis('off')

    plt.tight_layout()
    plt.show()


#esta se ha modificado porque no salía bien con nuestros datos
def pinta_distribucion_categoricas2(df, columnas_categoricas, relativa=False, mostrar_valores=False): #SE HA MODIFICADO, SE VEIA FATAL
    import matplotlib.pyplot as plt
    import seaborn as sns

    sns.set_theme(style="whitegrid")

    num_vars = len(columnas_categoricas)
    fig, axes = plt.subplots(num_vars, 1, figsize=(14, 4 * num_vars))
    if num_vars == 1:
        axes = [axes]

    for ax, col in zip(axes, columnas_categoricas):
        serie = df[col].value_counts(normalize=relativa).sort_values(ascending=True)
        categorias = serie.index
        valores = serie.values

        # Decide orientación según número de categorías
        if len(categorias) > 6 or max([len(str(c)) for c in categorias]) > 12:
            sns.barplot(y=categorias, x=valores, ax=ax, palette="viridis")
            ax.set_xlabel("Frecuencia relativa" if relativa else "Frecuencia")
            ax.set_ylabel("")
        else:
            sns.barplot(x=categorias, y=valores, ax=ax, palette="viridis")
            ax.set_ylabel("Frecuencia relativa" if relativa else "Frecuencia")
            ax.set_xlabel("")
            ax.tick_params(axis="x", rotation=45)

        ax.set_title(f"Distribución de {col}", fontsize=14)

        if mostrar_valores:
            for i, v in enumerate(valores):
                if len(categorias) > 6:
                    ax.text(v, i, f"{v:.2f}" if relativa else f"{int(v)}", va="center", ha="left", fontsize=10)
                else:
                    ax.text(i, v, f"{v:.2f}" if relativa else f"{int(v)}", ha="center", va="bottom", fontsize=10)

    plt.tight_layout()
    plt.show()

#-----

#Otras funciones:

#Clasificación según cardinaalidad
def tabla_cardinalidad(df):
    resultados = []

    for col in df:
        cardinalidad = df[col].nunique()
        porc_cardinalidad = cardinalidad / len(df) * 100
        tipo = df[col].dtypes

        if col == "CCAA" or col =="año":
            clasifica_como = "Categorica"

        elif cardinalidad <= 5:
            clasifica_como = 'Binaria'
        elif cardinalidad <= 10:
            clasifica_como = 'Categorica'
        elif 10 < cardinalidad <= 30:
            clasifica_como = 'Numerica discreta'
        else:
            clasifica_como = 'Numerica continua'

        resultados.append([col, cardinalidad, porc_cardinalidad, clasifica_como, tipo])

    df_out = pd.DataFrame(resultados,
                          columns=['columna_analisis','Cardinalidad','%_Cardinalidad','Clasificada_como','tipo'])
    
    return df_out


#Rango intercuartílico
def get_IQR(df, col):
    return df[col].quantile(0.75) - df[col].quantile(0.25)



#Detección de outliers
def outliers_df(df,col):
    df_out = pd.DataFrame()
    df_out['Outliers_izq'] = df[col].quantile(0.25) - 1.5*(df[col].quantile(0.75) - df[col].quantile(0.25)) # Outliers de la izquierda
    df_out['Outliers_der'] = df[col].quantile(0.75) + 1.5*(df[col].quantile(0.75) - df[col].quantile(0.25)) # Outliers de la derecha
    return df_out


#Coeficiente ed varianza
def variabilidad(df):
    df_var = df.describe().loc[["std","mean"]].T #pasamos por parametro el df_describe, me quedo con la desviacion estandar y media y el traspuesto
    df_var["CV"] = (df_var["std"]/df_var["mean"]) #*100 #creo una nueva columna que es el coeficiente de variacion DESVIACIÓN / MEDIA
    return df_var
#alta variabilidad =>30%


#pinta lineplots por grupos
def plot_grupos_ccaa(
    df,
    col_ccaa="CCAA",
    col_precio_aut="precio_compra_autonomico(m2)",
    col_precio_nac="precio_compra_nacional(m2)",
    col_anio="año",
    grupo=5,
    titulo_general="Evolución del precio de compra por CCAA (agrupadas)",
    palette_name="husl"
):
    sns.set_theme(style="white", context="talk")

    ccaas = sorted(df[col_ccaa].dropna().unique())
    palette = sns.color_palette(palette_name, grupo)

    espana = (
        df.groupby(col_anio)[col_precio_nac]
        .mean()
        .reset_index()
    )

    fig, axes = plt.subplots(2, 2, figsize=(16, 10))
    axes = axes.flatten()

    for i, ax in enumerate(axes):
        bloque = ccaas[i*grupo : (i+1)*grupo]

        sns.lineplot(
            data=espana,
            x=col_anio,
            y=col_precio_nac,
            ax=ax,
            color="black",
            linewidth=3,
            label="España",
            alpha=0.9
        )

        for j, ccaa in enumerate(bloque):
            subset = df[
                (df[col_ccaa] == ccaa) &
                (df[col_precio_aut].notna()) &
                (df[col_anio].notna())
            ]

            sns.lineplot(
                data=subset,
                x=col_anio,
                y=col_precio_aut,
                ax=ax,
                label=ccaa,
                linewidth=2.2,
                color=palette[j % len(palette)]
            )

        ax.set_title(
            f"Grupo {i*grupo+1}–{min((i+1)*grupo, len(ccaas))}",
            fontsize=18,
            weight="bold"
        )
        ax.set_xlabel("")
        ax.set_ylabel("€/m²")
        ax.grid(alpha=0.15)
        ax.set_facecolor("white")

        #keyenda un poco más grande y compacta
        legend_params = dict(
            frameon=False,
            fontsize=10.5,
            loc="upper left",
            labelspacing=0.25,
            borderpad=0.25,
            handlelength=1.8,
            handletextpad=0.5
        )

        # Ajuste especial SOLO para el gráfico inferior derecho
        if i == 3:
            ax.legend(bbox_to_anchor=(0.02, 0.85), **legend_params)
        else:
            ax.legend(bbox_to_anchor=(0.02, 0.92), **legend_params)

    fig.suptitle(titulo_general, fontsize=24, weight="bold", y=1.02)

    plt.tight_layout()
    plt.show()

#pinta evolucion de dos variables por tres gráficos
def plot_triple_evolucion(df):
    import seaborn as sns
    import matplotlib.pyplot as plt

    fig, axes = plt.subplots(1, 3, figsize=(18, 5))
    sns.set_style("whitegrid")

    # 1. PARO AUTONÓMICO VS NACIONAL
    sns.lineplot(
        data=df,
        x="año",
        y="paro_autonomico_total(%)",
        marker="o",
        label="Autonómico",
        ax=axes[0]
    )
    sns.lineplot(
        data=df,
        x="año",
        y="paro_nacional_total(%)",
        marker="o",
        label="Nacional",
        ax=axes[0]
    )
    axes[0].set_title("Paro (%)")
    axes[0].set_ylabel("Tasa (%)")
    axes[0].set_xlabel("Año")
    axes[0].legend()

    # 2. PRECIO DE COMPRA
    sns.lineplot(
        data=df,
        x="año",
        y="precio_compra_autonomico(m2)",
        marker="*",
        label="Compra autonómico",
        ax=axes[1]
    )
    sns.lineplot(
        data=df,
        x="año",
        y="precio_compra_nacional(m2)",
        marker="*",
        label="Compra nacional",
        ax=axes[1]
    )
    axes[1].set_title("Compra (€/m2)")
    axes[1].set_ylabel("€/m2")
    axes[1].set_xlabel("Año")
    axes[1].legend()

    # 3. PRECIO DE ALQUILER
    colors = sns.color_palette("viridis", 2)

    sns.lineplot(
        data=df,
        x="año",
        y="precio_alquiler_autonomico(m2)",
        marker="x",
        label="Alquiler autonómico",
        color=colors[0],
        ax=axes[2]
    )
    sns.lineplot(
        data=df,
        x="año",
        y="precio_alquiler_nacional(m2)",
        marker="x",
        label="Alquiler nacional",
        color=colors[1],
        ax=axes[2]
    )
    axes[2].set_title("Alquiler (€/m2)")
    axes[2].set_ylabel("€/m2")
    axes[2].set_xlabel("Año")
    axes[2].legend()

    plt.tight_layout()
    plt.show()


 #pinta dos graficos con twinx, para poder tener doble eje y representar dos varibales una por eje
def plot_compra_vs_alquiler(df_auto, df_nac):
    fig, axes = plt.subplots(1, 2, figsize=(16, 5))
    sns.set_style("whitegrid")

    ax1 = axes[0]
    ax1.plot(df_auto["año"], df_auto["precio_compra_autonomico(m2)"] / 1000,
             marker="o", color="tab:blue", label="Compra autonómica (miles €/m2)")
    ax1.set_ylabel("Compra (miles €/m2)", color="tab:blue")
    ax1.tick_params(axis="y", labelcolor="tab:blue")

    ax1b = ax1.twinx()
    ax1b.plot(df_auto["año"], df_auto["precio_alquiler_autonomico(m2)"],
              marker="x", color="tab:red", label="Alquiler autonómico (€/m2)")
    ax1b.set_ylabel("Alquiler (€/m2)", color="tab:red")
    ax1b.tick_params(axis="y", labelcolor="tab:red")

    ax1.set_title("Autonómico: compra vs alquiler (media CCAA)")
    ax1.set_xlabel("Año")

    lines1, labels1 = ax1.get_legend_handles_labels()
    lines2, labels2 = ax1b.get_legend_handles_labels()
    ax1.legend(lines1 + lines2, labels1 + labels2, loc="upper left")

    ax2 = axes[1]
    ax2.plot(df_nac["año"], df_nac["precio_compra_nacional(m2)"] / 1000,
             marker="o", color="tab:blue", label="Compra nacional (miles €/m2)")
    ax2.set_ylabel("Compra (miles €/m2)", color="tab:blue")
    ax2.tick_params(axis="y", labelcolor="tab:blue")

    ax2b = ax2.twinx()
    ax2b.plot(df_nac["año"], df_nac["precio_alquiler_nacional(m2)"],
              marker="x", color="tab:red", label="Alquiler nacional (€/m2)")
    ax2b.set_ylabel("Alquiler (€/m2)", color="tab:red")
    ax2b.tick_params(axis="y", labelcolor="tab:red")

    ax2.set_title("Nacional: compra vs alquiler")
    ax2.set_xlabel("Año")

    lines1, labels1 = ax2.get_legend_handles_labels()
    lines2, labels2 = ax2b.get_legend_handles_labels()
    ax2.legend(lines1 + lines2, labels1 + labels2, loc="upper left")

    plt.tight_layout()
    plt.show()

 #pinta dos gráficos con twinx, como el anterior, pero se añade una linea mas de paro
def plot_compra_alquiler_paro(df_auto, df_nac):
    fig, axes = plt.subplots(1, 2, figsize=(18, 6))
    sns.set_style("whitegrid")

    ax1 = axes[0]
    ax1.plot(df_auto["año"],
             df_auto["precio_compra_autonomico(m2)"] / 1000,
             marker="o", color="tab:blue",
             label="Compra autonómica (miles €/m2)")
    ax1.set_ylabel("Compra (miles €/m2)", color="tab:blue")
    ax1.tick_params(axis="y", labelcolor="tab:blue")

    ax1b = ax1.twinx()
    ax1b.plot(df_auto["año"],
              df_auto["precio_alquiler_autonomico(m2)"],
              marker="x", color="tab:red",
              label="Alquiler autonómico (€/m2)")
    ax1b.set_ylabel("Alquiler (€/m2)", color="tab:red")
    ax1b.tick_params(axis="y", labelcolor="tab:red")

    ax1c = ax1.twinx()
    ax1c.spines["right"].set_position(("axes", 1.12))
    ax1c.plot(df_auto["año"],
              df_auto["paro_autonomico_total(%)"],
              marker="s", color="tab:green",
              label="Paro autonómico (%)")
    ax1c.set_ylabel("Paro (%)", color="tab:green")
    ax1c.tick_params(axis="y", labelcolor="tab:green")

    ax1.set_title("Autonómico: compra, alquiler y paro (media CCAA)")
    ax1.set_xlabel("Año")

    lines1, labels1 = ax1.get_legend_handles_labels()
    lines2, labels2 = ax1b.get_legend_handles_labels()
    lines3, labels3 = ax1c.get_legend_handles_labels()
    ax1.legend(lines1 + lines2 + lines3,
               labels1 + labels2 + labels3,
               loc="upper left")

    ax2 = axes[1]
    ax2.plot(df_nac["año"],
             df_nac["precio_compra_nacional(m2)"] / 1000,
             marker="o", color="tab:blue",
             label="Compra nacional (miles €/m2)")
    ax2.set_ylabel("Compra (miles €/m2)", color="tab:blue")
    ax2.tick_params(axis="y", labelcolor="tab:blue")

    ax2b = ax2.twinx()
    ax2b.plot(df_nac["año"],
              df_nac["precio_alquiler_nacional(m2)"],
              marker="x", color="tab:red",
              label="Alquiler nacional (€/m2)")
    ax2b.set_ylabel("Alquiler (€/m2)", color="tab:red")
    ax2b.tick_params(axis="y", labelcolor="tab:red")

    ax2c = ax2.twinx()
    ax2c.spines["right"].set_position(("axes", 1.12))
    ax2c.plot(df_nac["año"],
              df_nac["paro_nacional_total(%)"],
              marker="s", color="tab:green",
              label="Paro nacional (%)")
    ax2c.set_ylabel("Paro (%)", color="tab:green")
    ax2c.tick_params(axis="y", labelcolor="tab:green")

    ax2.set_title("Nacional: compra, alquiler y paro")
    ax2.set_xlabel("Año")

    lines1, labels1 = ax2.get_legend_handles_labels()
    lines2, labels2 = ax2b.get_legend_handles_labels()
    lines3, labels3 = ax2c.get_legend_handles_labels()
    ax2.legend(lines1 + lines2 + lines3,
               labels1 + labels2 + labels3,
               loc="upper left")

    plt.tight_layout()
    plt.show()


#pinta la brechade género
def plot_brecha_ccaa(df, ccaa):
    df_ccaa = df[df["CCAA"] == ccaa]

    tabla = (
        df_ccaa
        .pivot_table(
            index="año",
            columns="genero",
            values="paro_autonomico_total(%)"
        )
        .sort_index()
    )

    tabla["Brecha"] = tabla["Mujeres"] - tabla["Hombres"]

    plt.figure(figsize=(12,6))

    # Hombres y Mujeres
    plt.plot(tabla.index, tabla["Hombres"], marker="o", label="Hombres")
    plt.plot(tabla.index, tabla["Mujeres"], marker="o", label="Mujeres")

    # Brecha
    plt.plot(
        tabla.index,
        tabla["Brecha"],
        color="black",
        linestyle="--",
        marker="o",
        label="Brecha Mujeres - Hombres"
    )

    plt.axhline(0, color="gray", linestyle=":", linewidth=1)

    plt.title(f"Brecha de paro Mujeres - Hombres: {ccaa}")
    plt.xlabel("Año")
    plt.ylabel("Tasa de paro (%) / Diferencia")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
  