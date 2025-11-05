import pandas as pd
import matplotlib.pyplot as plt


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


# Get all unique countries
all_countries = sorted(data_melted['Country Name'].unique())

print(f"Generating plots for {len(all_countries)} countries...\n")

# Loop through all countries and generate plots
for idx, selected_country in enumerate(all_countries, 1):
    country_trend = data_melted[data_melted['Country Name'] == selected_country]

    if not country_trend.empty:
        plt.figure(figsize=(10, 6))
        for level in country_trend['Level'].unique():
            subset = country_trend[country_trend['Level'] == level]
            plt.plot(subset['Year'], subset['Gender Parity Index'], label=level, linewidth=2)

        plt.axhline(y=1, color='gray', linestyle='--', label='Parity (1.0)')
        plt.title(f"Gender Parity Index in Education ({selected_country}, 2000-2023)", fontsize=14)
        plt.xlabel("Year")
        plt.ylabel("Gender Parity Index (Girls/Boys)")
        plt.xticks(rotation=45)
        plt.legend()
        plt.grid(True)
        plt.tight_layout()
        plt.show()
        print(f"[{idx}/{len(all_countries)}] Generated plot for: {selected_country}")
    else:
        print(f"[{idx}/{len(all_countries)}] No data available for {selected_country}.")

print("\nAll plots generated successfully!")
