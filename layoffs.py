import pandas as pd
from matplotlib import pyplot as plt

df = pd.read_csv('layoffs.csv').dropna(subset=['location', 'date', 'industry', 'source', 'stage', 'country'])


# x = df.info()
# y = df.isna().sum()
df['date'] = pd.to_datetime(df['date'])
df['date_added'] = pd.to_datetime(df['date_added'])
# print(df.duplicated().sum())
df = df.drop_duplicates()
def func(n):
    return df.groupby(n)['total_laid_off'].sum().sort_values(ascending=False)
    

company = func('company').head(10)
country = func('country').head(10)
industry = func('industry').head(10)
date_year = df['date'].dt.strftime('%Y').value_counts()

country.plot(kind='barh')
plt.title('Most lay offs by country')
plt.show()
# US are the top country who laid offs workers at number 600,000+-
company.plot(kind='barh')
plt.title('Most lay offs by company ')
plt.show()
# Amazon be the most company who laid off 50,000+- workers
industry.plot(kind='barh')
plt.title('Most lay offs by industry')
plt.show()
# Others is most laid off job, but since other in this case is unknown and can be mixed up by more than one job, 
# i have to choose retail is the most laid off job in this data
date_year.plot(kind='bar')
plt.xlabel('Year')
plt.title('Total layoffs each year')
plt.show()
#Year 2023 be the most laid offs in this data
stage_avg = df.groupby('stage')['percentage_laid_off'].mean().sort_values(ascending=False)
stage_avg.plot(kind='barh')
plt.title('Average layoff percentage by company stage')
plt.show()
#Seed company stage is the highest average percentage stage in this data
avg_percentage = df['percentage_laid_off'].median()
print(f'Average percentage laid off by company : {avg_percentage}')
#The laid off percentage average in this data is 0.17
