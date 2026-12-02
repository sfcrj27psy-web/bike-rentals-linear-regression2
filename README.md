# 기온에 따른 서울 따릉이 대여량 예측

인덕대학교 데이터 분석 기말 프로젝트  
학번 __________　이름 __________

## 데이터와 실행

서울 공공자전거의 2017-12-01~2018-11-30 시간별 관측 8,760행이다. 제출 CSV는 UCI 공식 ZIP에서 그대로 추출한 `SeoulBikeData.csv`다.

Easwaramoorthy, S. (2020). *Seoul Bike Sharing Demand* [Dataset]. UCI Machine Learning Repository. [자료 설명](https://archive.ics.uci.edu/dataset/560/seoul+bike+sharing+demand) · [DOI](https://doi.org/10.24432/C5F62R) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)  
관련 논문: Sathishkumar, V. E., Park, J., & Cho, Y. (2020). *Using data mining techniques for bike sharing demand prediction in metropolitan city*. [DOI](https://doi.org/10.1016/j.comcom.2020.02.007)

[Colab 노트북](https://colab.research.google.com/drive/1Hl4-nlg5UdkcW_eBmvyqHFwU2v4tXUWw) 또는 동봉 IPYNB를 열고 **런타임 → 모두 실행**을 선택한다. 로컬에서는 CSV와 PY가 들어 있는 폴더에서 아래 명령을 실행한다. 원본 CSV가 없으면 UCI 공식 ZIP에서 자동으로 받는다.

```bash
python -m pip install numpy pandas matplotlib scikit-learn
python seoul_bike_regression.py
```

## 분석 방법과 결과

결측치와 중복 행은 각각 0개였다. 날짜는 일/월/년 형식으로 파싱했다. 날짜별로 기온을 평균 내고 대여 건수를 합산해 365일을 얻었다. 비운영 표시가 있는 295시간도 관측된 대여 건수에 포함했다. 앞 292일을 학습하고 2018-09-19~2018-11-30의 73일을 평가했다. 학습 상관계수는 0.7765다. 회귀식은 `예측 대여 건수 = 8117.685 + 646.033 × 일평균 기온(°C)`이다.

| 지표 | 선형회귀 | 학습 평균 기준 |
|---|---:|---:|
| MAE (건) | 8,309.194 | 7,372.790 |
| MSE (건²) | 93,556,556.514 | 82,620,738.579 |
| RMSE (건) | 9,672.464 | 9,089.595 |
| R² | −0.1673 | −0.0308 |

선형회귀 MAE는 기준 모델보다 12.7% 컸다. 음의 R²는 평가 기간 실제 평균을 상수로 쓸 때보다 제곱오차가 크다는 뜻이다. 실사용에 앞서 예보 기온, 강수, 달력, 운영 정보를 반영하고 여러 미래 구간에서 다시 평가할 수 있다.

## GitHub

저장소에 PPTX, IPYNB, PY, README와 출처가 적힌 원본 CSV를 올린다. 웹에서 **Add file → Upload files → Commit changes**를 사용하거나, 로컬에서 `git init -b main`, `git add`, `git commit`, `git remote add origin <URL>`, `git push -u origin main` 순서로 진행한다. 저장소에서 파일과 커밋을 확인한 후 URL을 제출한다.
