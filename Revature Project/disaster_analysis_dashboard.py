import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("public_emdat_project.csv", encoding='latin1')  # Adjust encoding if needed
df.columns = df.columns.str.strip()

# Menu options
def show_menu():
    print("\n📊 Disaster Analysis Menu:")
    print("1. Top 10 Disaster Types")
    print("2. Total Deaths per Country")
    print("3. Deaths vs. Affected Scatter Plot")
    print("4. Disaster Type Distribution")
    print("5. Total Disasters by Region")
    print("6. Heatmap of Missing Data")
    print("7. Correlation Heatmap")
    print("8. Bar Plot of Total Affected by Disaster Group")
    print("9. Pie Chart of Top 5 Countries by No. of Disasters")
    print("0. Exit")

def plot_option(option):
    plt.clf()  # Clear any previous figure

    if option == 1:
        top_types = df['Disaster Type'].value_counts().head(10)
        sns.barplot(x=top_types.values, y=top_types.index)
        plt.title("Top 10 Disaster Types")
        plt.xlabel("Count")
        plt.ylabel("Disaster Type")

    elif option == 2:
        deaths = df.groupby('Country')['Total Deaths'].sum().sort_values(ascending=False).head(10)
        deaths.plot(kind='barh', color='salmon')
        plt.title("Total Deaths per Country")
        plt.xlabel("Deaths")
        plt.ylabel("Country")

    elif option == 3:
        sns.scatterplot(data=df, x='Total Affected', y='Total Deaths', hue='Disaster Type')
        plt.title("Deaths vs. Affected (by Disaster Type)")

    elif option == 4:
        plt.figure(figsize=(8,8))
        df['Disaster Type'].value_counts().plot.pie(autopct='%1.1f%%')
        plt.title("Disaster Type Distribution")
        plt.ylabel("")

    elif option == 5:
        region_disasters = df['Region'].value_counts().head(10)
        sns.barplot(y=region_disasters.index, x=region_disasters.values)
        plt.title("Top 10 Regions by Disaster Count")
        plt.xlabel("Disaster Count")

    elif option == 6:
        sns.heatmap(df.isnull(), cbar=False)
        plt.title("Missing Data Heatmap")

    elif option == 7:
        numeric_df = df.select_dtypes(include='number')
        corr = numeric_df.corr()
        sns.heatmap(corr, annot=True, cmap='coolwarm', fmt=".2f")
        plt.title("Correlation Heatmap")

    elif option == 8:
        group_affected = df.groupby('Disaster Group')['Total Affected'].sum().sort_values(ascending=False)
        sns.barplot(x=group_affected.values, y=group_affected.index)
        plt.title("Total Affected by Disaster Group")
        plt.xlabel("Affected")

    elif option == 9:
        top_countries = df['Country'].value_counts().head(5)
        top_countries.plot.pie(autopct='%1.1f%%')
        plt.title("Top 5 Countries by Disaster Count")
        plt.ylabel("")

    else:
        print("❌ Invalid Option")
        return

    plt.tight_layout()
    plt.show()

# Main loop
while True:
    show_menu()
    try:
        choice = int(input("\nEnter your choice (0 to 9): "))
        if choice == 0:
            print("✅ Exiting program.")
            break
        plot_option(choice)
    except ValueError:
        print("❗ Please enter a valid number.")
