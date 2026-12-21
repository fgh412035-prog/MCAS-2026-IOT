import numpy as np
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

data = np.loadtxt("Bank_Customer.csv", skiprows=1, dtype=str, delimiter=',')

'''
Your work
非數值型資料需轉換成數值型資料 (country, gender)
去除掉無意義的特徵類別 (customer_id)
標準化特徵 (StandardScaler)
'''
country_categories = np.unique(data[:, 2])
gender_categories = np.unique(data[:, 3])

# 不取第 0 欄 customer_id（無意義的特徵），也不取第 11 欄 churn（目標）
numeric_columns = [1, 4, 5, 6, 7, 8, 9, 10]
numeric_features = data[:, numeric_columns].astype(float)

# One-Hot：把 country、gender 轉成 0/1 數值欄位
country_features = np.column_stack(
    [data[:, 2] == category for category in country_categories]
).astype(float)
gender_features = np.column_stack(
    [data[:, 3] == category for category in gender_categories]
).astype(float)

features = np.column_stack(
    (numeric_features, country_features, gender_features)
)
target = data[:, 11].astype(int)
feature_names = (
    [
        "credit_score", "age", "tenure", "balance", "products_number",
        "credit_card", "active_member", "estimated_salary",
    ]
    + [f"country_{category}" for category in country_categories]
    + [f"gender_{category}" for category in gender_categories]
)

'''
Your work
切割 data 為 x_train, x_test, y_train, y_test
請學習 train_test_split 的使用方法
'''
x_train, x_test, y_train, y_test = train_test_split(
    features,
    target,
    test_size=0.2,
    random_state=42,
    stratify=target,
)

# 先切割，再只用訓練資料 fit 標準化，避免測試資料的資訊洩漏
scaler = StandardScaler()
x_train = scaler.fit_transform(x_train)
x_test = scaler.transform(x_test)

# 存檔：訓練資料在前、測試資料在後，is_test 欄位 0 = 訓練、1 = 測試
train_part = np.column_stack((x_train, y_train, np.zeros(len(y_train))))
test_part = np.column_stack((x_test, y_test, np.ones(len(y_test))))
pre_data = np.vstack((train_part, test_part))

fmt = ["%.6f"] * len(feature_names) + ["%d", "%d"]
np.savetxt(
    "Bank_Customer_Preprocessed.csv",
    pre_data,
    delimiter=",",
    fmt=fmt,
    header=",".join(feature_names + ["churn", "is_test"]),
    comments="",
)


from sklearn.linear_model import LogisticRegression
# 決策分類器
clf = LogisticRegression()

# 使用訓練集來訓練我們的分類器
clf.fit(x_train, y_train)
# 測試資料集中進行預測
pred = clf.predict(x_test)

#print (pred) # 預測分類，即客戶是否流失
#print (y_test) # 分類
print (str(accuracy_score(y_test, pred)*100 ) + "% ")   # 預測精度