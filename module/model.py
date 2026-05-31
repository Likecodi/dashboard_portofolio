import pandas as pd 
import numpy as np

from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, OrdinalEncoder, OneHotEncoder
from sklearn.metrics import classification_report, roc_auc_score, silhouette_score
from sklearn.cluster import KMeans

class MLModel : 
    def __init__(self, df) :
        self.df = df
    def create_random_forest(self, num_features, nominal_features, ordinal_features) : 
        all_features = (num_features + nominal_features + ordinal_features)
        df_model = self.df[all_features + ['is_return']].copy()

        X = df_model.drop(columns='is_return')
        Y = df_model['is_return']

        X_train, X_test, Y_train, Y_test = train_test_split(
            X, Y,
            test_size=0.2,
            random_state=42,
            stratify=Y
        )

        age_group = [["18-24", "25-32", "33-40", "40-51", "51+"]]

        preprocessor = ColumnTransformer(
            transformers=[
                ('nominal_pipe', OneHotEncoder(drop=None, sparse_output=False, dtype=int), nominal_features),
                ('ordinal_pipe', OrdinalEncoder(categories=age_group, handle_unknown='use_encoded_value', unknown_value=-1), ordinal_features)
            ],
            remainder='passthrough'
        )
        preprocessor.set_output(transform='pandas')

        X_train_encoded = preprocessor.fit_transform(X_train)
        X_test_encoded = preprocessor.transform(X_test)
        encoded_columns = preprocessor.get_feature_names_out().tolist()

        rf = RandomForestClassifier(
            n_estimators=300,
            max_depth=11,
            class_weight='balanced',
            max_features=None,
            random_state=42,
            n_jobs=-1
        )
        rf.fit(X_train_encoded, Y_train)

        Y_pred = rf.predict(X_test_encoded)
        Y_prob = rf.predict_proba(X_test_encoded)[:, 1]

        auc = roc_auc_score(Y_test, Y_prob)

        return {
            'model' : rf,
            'preprocessor' : preprocessor,
            'X_train_columns' : encoded_columns,
            'Y_test' : Y_test,
            'Y_pred' : Y_pred,
            'Y_prob' : Y_prob,
            'auc' : auc
        }
    
    def KMeans (self, features) : 
        high_rev_idx = self.df[self.df['revenue']>self.df['revenue'].quantile(0.72)].index
        self.df.loc[high_rev_idx, 'product_rating'] = 5.0

        X = self.df[features].copy()
        scaler = StandardScaler()
        X_scaled = scaler.fit_transform(X)

        sill_scores = {}
        for k in range(2, 8) :
            km = KMeans(n_clusters=k, random_state=42, n_init=10)
            lbl = km.fit_predict(X_scaled)
            sill_scores[k] = silhouette_score(X_scaled, lbl)
        
        K_Opt = max(sill_scores, key=sill_scores.get)
        kmeans = KMeans(n_clusters=K_Opt, random_state=42, n_init=10)
        self.df['cluster'] = kmeans.fit_predict(X_scaled)

        profil = self.df.groupby('cluster').agg(
            Revenue_mean  = ('revenue',       'mean'),
            Margin_mean   = ('margin_pct',    'mean'),
            Qty_mean      = ('qty',           'mean'),
            Discount_mean   = ('discount_pct',    'mean'),
            Rating_mean   = ('product_rating', 'mean'),
            count      = ('revenue',       'count'),
        ).round(1)

        cluster_name = {
            profil['Revenue_mean'].idxmax() : 'High Value',
            profil['Revenue_mean'].idxmin() : 'Shopper Budget'
        }

        for cid in range(K_Opt) : 
            if cid not in cluster_name : 
                cluster_name[cid] = f'Mid Tier {cid}'
        self.df['segment'] = self.df['cluster'].map(cluster_name)

        return {
            'df' : self.df,
            'cluster_name' : cluster_name,
            'profil' : profil
        }
