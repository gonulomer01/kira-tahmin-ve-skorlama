import os
import pickle
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score


def modelleri_egit():
    df = pd.read_csv("veri/temiz_kira_verisi.csv")
    os.makedirs("model", exist_ok=True)
    os.makedirs("gorseller", exist_ok=True)

    X_ham = df.drop("kira", axis=1)
    y = df["kira"]

    X = pd.get_dummies(X_ham)

    X_egitim, X_test, y_egitim, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    modeller = {
        "Doğrusal Regresyon": LinearRegression(),
        "Rastgele Orman": RandomForestRegressor(random_state=42),
        "Gradyan Artırma": GradientBoostingRegressor(random_state=42)
    }

    sonuclar = []
    en_iyi_r2 = -999.0
    en_iyi_model = None
    en_iyi_model_adi = ""
    en_iyi_tahminler = None

    for model_adi, model in modeller.items():
        model.fit(X_egitim, y_egitim)
        tahminler = model.predict(X_test)

        mae = mean_absolute_error(y_test, tahminler)
        rmse = np.sqrt(mean_squared_error(y_test, tahminler))
        r2 = r2_score(y_test, tahminler)

        sonuclar.append({
            "Model": model_adi,
            "MAE (TL)": round(mae, 2),
            "RMSE (TL)": round(rmse, 2),
            "R2 Skoru": round(r2, 4)
        })

        if r2 > en_iyi_r2:
            en_iyi_r2 = r2
            en_iyi_model = model
            en_iyi_model_adi = model_adi
            en_iyi_tahminler = tahminler

    sonuclar_df = pd.DataFrame(sonuclar)
    sonuclar_df = sonuclar_df.sort_values(by="R2 Skoru", ascending=False).reset_index(drop=True)
    sonuclar_df.to_csv("model/model_sonuclari.csv", index=False)

    model_paketi = {
        "model": en_iyi_model,
        "sutunlar": list(X.columns),
        "model_adi": en_iyi_model_adi
    }

    with open("model/kira_modeli.pkl", "wb") as dosya:
        pickle.dump(model_paketi, dosya)

    plt.figure(figsize=(7, 6))
    plt.scatter(y_test, en_iyi_tahminler, alpha=0.7)
    en_kucuk = min(y_test.min(), en_iyi_tahminler.min())
    en_buyuk = max(y_test.max(), en_iyi_tahminler.max())
    plt.plot([en_kucuk, en_buyuk], [en_kucuk, en_buyuk], color="red", linestyle="--")
    plt.title("Gerçek Kira vs Tahmin Edilen Kira (" + en_iyi_model_adi + ")")
    plt.xlabel("Gerçek Kira (TL)")
    plt.ylabel("Tahmin Edilen Kira (TL)")
    plt.tight_layout()
    plt.savefig("gorseller/gercek_vs_tahmin.png")
    plt.close()

    print(sonuclar_df)
    print("Secilen en iyi model:", en_iyi_model_adi)
    return sonuclar_df, model_paketi


if __name__ == "__main__":
    modelleri_egit()
