
!pip install pandas

import pandas

df=pandas.read_csv("/content/genz_social_media_usage_1M.csv")

df

df.head(10)

df.tail(10)

df.shape

df.columns

df.info()

!pip install matplotlib

!pip install seaborn

import seaborn
seaborn.barplot(x="gender",y="age",data=df)

seaborn.countplot(x="gender",data=df)

seaborn.scatterplot(x="age",y="num_platforms_used",data=df)

df[['age','num_platforms_used']].corr()

corr=df[['age','num_platforms_used']].corr()

seaborn.heatmap(corr,annot=True)

df.isnull().sum()

!pip install scikit.learn

df.info()

from sklearn.preprocessing import LabelEncoder
le=LabelEncoder()
df["primary_platform"]=le.fit_transform(df["primary_platform"])
df["country"]=le.fit_transform(df["country"])

df.info()

df.isnull().sum()

df['primary_platform']=df['primary_platform'].fillna(df['primary_platform'].mode()[0])
df['num_platforms_used']=df['num_platforms_used'].fillna(df['num_platforms_used'].mode()[0])
df['purpose']=df['purpose'].fillna(df['purpose'].mode()[0])
df['avg_session_minutes']=df['avg_session_minutes'].fillna(df['avg_session_minutes'].mode()[0])
df['night_usage']=df['night_usage'].fillna(df['night_usage'].mode()[0])
df['mental_health_score']=df['mental_health_score'].fillna(df['mental_health_score'].mode()[0])
df['addiction_level']=df['addiction_level'].fillna(df['addiction_level'].mode()[0])
df['screen_time_before_sleep']=df['screen_time_before_sleep'].fillna(df['screen_time_before_sleep'].mode()[0])

df.drop(columns='screen_time_before_sleep',axis=1)

df.isnull().sum()