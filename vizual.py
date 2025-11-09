import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


def create_visualizations(VIZUAL):
    try:
        df = pd.read_csv(VIZUAL)

        ### ---- ГРАФИК 1. Гистограмма распределения зарплат
        plt.figure(figsize=(12, 6))
        sns.histplot(df['Salary'], bins=30, kde=True, color='skyblue')
        plt.title('Распределение зарплат сотрудников')
        plt.xlabel('Зарплата')
        plt.ylabel('Количество сотрудников')
        plt.grid(True)
        plt.savefig('visualizations/salary_distribution.png')
        plt.close()

        ### ---- ГРАФИК 2. График зависимости возраста от зарплаты
        plt.figure(figsize=(12, 6))
        sns.scatterplot(x='Age', y='Salary', hue='Position', data=df, alpha=0.7)
        plt.title('Зависимость зарплаты от возраста')
        plt.xlabel('Возраст')
        plt.ylabel('Зарплата ($)')
        plt.legend(title='Должность')
        plt.grid(True)
        plt.savefig('visualizations/age_salary.png')
        plt.close()

        ### ---- ГРАФИК 3. Столбчатая диаграмма количества сотрудников по должностям
        plt.figure(figsize=(10, 6))
        position_counts = df['Position'].value_counts()
        sns.barplot(x=position_counts.values, y=position_counts.index, palette='magma')
        plt.title('Распределение сотрудников по должностям')
        plt.xlabel('Количество сотрудников')
        plt.ylabel('Должность')
        plt.grid(True)
        plt.savefig('visualizations/position_distribution.png')
        plt.close()

    except FileNotFoundError:
        print("Ошибка: Файл не найден")
    except pd.errors.EmptyDataError:
        print("Ошибка: Файл пустой")
    except Exception as e:
        print(f"Произошла ошибка при создании визуализаций: {str(e)}")

if __name__ == "__main__":
    create_visualizations('employees.csv')
