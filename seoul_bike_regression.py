# 인덕대학교 데이터 분석 기말 프로젝트: 기온에 따른 서울 따릉이 대여량 예측
from io import BytesIO
from pathlib import Path
from urllib.request import urlopen
from zipfile import ZipFile
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

# 1. UCI 공식 원본 로딩
path = Path('SeoulBikeData.csv')
url = 'https://archive.ics.uci.edu/static/public/560/seoul+bike+sharing+demand.zip'
if not path.exists():
    with urlopen(url, timeout=30) as response:
        with ZipFile(BytesIO(response.read())) as archive:
            path.write_bytes(archive.read(path.name))
raw = pd.read_csv(path, encoding='latin1')
print('원본 크기:', raw.shape, '결측:', raw.isna().sum().sum(), '중복:', raw.duplicated().sum())

# 2. 날짜별 24개 시간 기록 확인. 운영하지 않은 날도 실제 대여 건수에 포함
hourly = raw[['Date', 'Hour', 'Temperature(°C)', 'Rented Bike Count', 'Functioning Day']].copy()
hourly.columns = ['date', 'hour', 'temp', 'count', 'open']
hourly['date'] = pd.to_datetime(hourly['date'], format='%d/%m/%Y')
assert hourly.notna().all().all() and not hourly.duplicated(['date', 'hour']).any()
assert hourly['hour'].between(0, 23).all() and hourly.groupby('date').size().eq(24).all()
assert hourly['count'].ge(0).all()
daily = hourly.groupby('date').agg(temp=('temp', 'mean'), count=('count', 'sum')).sort_index()
print('일별 관측:', len(daily), daily.index.min().date(), '~', daily.index.max().date(), '비운영 시간:', hourly['open'].eq('No').sum())

# 3. 앞 80%로 학습하고 나중 20%로 평가
cut = int(len(daily) * .8)
train, test = daily.iloc[:cut], daily.iloc[cut:]
model = LinearRegression().fit(train[['temp']], train['count'])
y = test['count']
pred = model.predict(test[['temp']])
base = np.full(len(test), train['count'].mean())
print('학습/평가:', len(train), len(test), '평가 기간:', test.index.min().date(), '~', test.index.max().date())
print(f'회귀식: {model.intercept_:.3f} + {model.coef_[0]:.3f} × temp')
print(f'학습 Pearson r: {train.temp.corr(train["count"]):.4f}')
for label, values in [('Linear regression', pred), ('Train mean baseline', base)]:
    mse = mean_squared_error(y, values)
    print(f'{label}: MAE={mean_absolute_error(y, values):.3f}, MSE={mse:.3f}, RMSE={np.sqrt(mse):.3f}, R²={r2_score(y, values):.4f}')
print(f'MAE 감소율: {100 * (1 - mean_absolute_error(y, pred) / mean_absolute_error(y, base)):.1f}%')

# 4. 회귀선 및 평가 기간의 실제/예측 일별 대여량
fig, axes = plt.subplots(1, 2, figsize=(13, 4.5), layout='constrained')
axes[0].scatter(train.temp, train['count'], s=17, alpha=.35, label='Train days')
axes[0].scatter(test.temp, y, s=18, alpha=.60, label='Test days')
grid = pd.DataFrame({'temp': np.linspace(daily.temp.min(), daily.temp.max(), 100)})
axes[0].plot(grid.temp, model.predict(grid), color='#882548', label='Fitted line')
axes[0].set(xlabel='Daily mean temperature (°C)', ylabel='Daily rentals', title='Seoul Bike: temperature and rentals')
axes[1].plot(test.index, y, label='Actual', alpha=.75)
axes[1].plot(test.index, pred, label='Predicted', color='#882548')
axes[1].set(ylabel='Daily rentals', title='Held-out days in date order')
axes[1].tick_params(axis='x', rotation=25)
for ax in axes:
    ax.legend()
    ax.grid(alpha=.18)
fig.savefig('seoul_bike_analysis.png', dpi=180)
plt.show()
