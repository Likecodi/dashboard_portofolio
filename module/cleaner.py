import pandas as pd 

class AllClean : 
    def __init__(self, df) : 
        self.df = df

# Remove Duplicate Columns
    def remove_duplicates(self, spec) :
        self.df = self.df.drop_duplicates(subset=spec)
        return self
    
# Standarize Specific Columns
    def standarize_columns (self, n_col) : 
        for col in n_col : 
            self.df[col] = self.df[col].astype("string").str.strip().str.title()
        return self

# Mapping 
    def mapping_column (self) : 
        category_map = {}
        channel_map = {
            'Shope' : 'Shopee'
        }
        region_map = {
            'Dki Jakarta' : 'DKI Jakarta'
        }


        self.df['category'] = self.df['category'].replace(category_map)
        self.df['channel'] = self.df['channel'].replace(channel_map)
        self.df['region'] = self.df['region'].replace(region_map)
        return self

# Missing Values Handle
    def handling_missing_values (self) : 
        #Categorical 
        for col in ['gender', 'device'] : 
            mode_value = self.df[col].mode()[0]
            self.df[col] = self.df[col].fillna(mode_value)

        #Numeric
        self.df['shipping_fee'] = self.df['shipping_fee'].fillna(self.df['shipping_fee'].median())
        self.df['review_count'] = self.df['review_count'].fillna(self.df['review_count'].median())
        self.df['product_rating'] = self.df.groupby('category')['product_rating'].transform(lambda x : x.fillna(x.median()))
        self.df['product_rating'] = self.df['product_rating'].fillna(self.df['product_rating'].median())
        return self

    def get_data(self) :
        return self.df
