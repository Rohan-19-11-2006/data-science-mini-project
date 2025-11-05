
import pandas as pd
import matplotlib.pyplot as plt
import ipywidgets as widgets
from IPython.display import display


primary = pd.read_csv("API_SE.ENR.PRIM.FM.ZS_DS2_en_csv_v2_6649.csv", skiprows=4)
secondary = pd.read_csv("API_SE.ENR.SECO.FM.ZS_DS2_en_csv_v2_6650.csv", skiprows=4)
tertiary = pd.read_csv("API_SE.ENR.TERT.FM.ZS_DS2_en_csv_v2_6646.csv", skiprows=4)



cols = ['Country Name', 'Country Code'] + [str(year) for year in range(2000, 2024)]
primary = primary[cols]
secondary = secondary[cols]
tertiary = tertiary[cols]

primary['Level'] = 'Primary'
secondary['Level'] = 'Secondary'
tertiary['Level'] = 'Tertiary'


for df in [primary, secondary, tertiary]:
    df.iloc[:, 2:-1] = df.iloc[:, 2:-1].apply(pd.to_numeric, errors='coerce')


combined = pd.concat([primary, secondary, tertiary], ignore_index=True)


data_melted = combined.melt(
    id_vars=['Country Name', 'Country Code', 'Level'],
    var_name='Year',
    value_name='Gender Parity Index'
)
data_melted['Year'] = data_melted['Year'].astype(int)
data_melted = data_melted.dropna(subset=['Gender Parity Index'])



country_dropdown = widgets.Dropdown(
    options=sorted(data_melted['Country Name'].unique()),
    description='Select Country:',
    layout=widgets.Layout(width='50%')
)


def plot_country_trend(selected_country):
    country_trend = data_melted[data_melted['Country Name'] == selected_country]

    if not country_trend.empty:
        plt.figure(figsize=(10, 6))
        for level in country_trend['Level'].unique():
            subset = country_trend[country_trend['Level'] == level]
            plt.plot(subset['Year'], subset['Gender Parity Index'], label=level, linewidth=2)

        plt.axhline(y=1, color='gray', linestyle='--', label='Parity (1.0)')
        plt.title(f"Gender Parity Index in Education ({selected_country}, 2000–2023)", fontsize=14)
        plt.xlabel("Year")
        plt.ylabel("Gender Parity Index (Girls/Boys)")
        plt.xticks(rotation=45)
        plt.legend()
        plt.grid(True)
        plt.tight_layout()
        plt.show()
    else:
        print(f"No data available for {selected_country}.")


widgets.interact(plot_country_trend, selected_country=country_dropdown)
