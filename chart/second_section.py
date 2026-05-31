import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

class SecondSection : 
    def __init__(self, df) :
        self.df = df
        self.colors_brand = {
            'Erigo'    : '#00C9A7',
            'Haka'     : '#00BFA6',
            'FableFind': '#00A6C6',
            'Overcast' : '#0086D1',
            'Noore'    : '#005F99',
        }
        self.colors_channel = {
            'Tokopedia'    : '#00C9A7',  
            'Shopee'       : '#00B8D9',  
            'Instagram'    : '#0096FF',  
            'Website'      : '#0077B6',  
            'Offline Store': '#023E8A',  
        }
        self.month_order = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September','October', 'November', 'December']

    def brand_revenue_trend(self) : 
        monthly_brand = self.df.groupby(['month_EN', 'brand'])['revenue'].sum().reset_index()
        monthly_brand['month_EN'] = pd.Categorical(monthly_brand['month_EN'], categories=self.month_order, ordered=True)
        pivot = monthly_brand.pivot(index='month_EN', columns='brand', values='revenue').fillna(0)

        fig = go.Figure()
        for brand in pivot.columns : 
            fig.add_trace(
                go.Scatter(
                    x=pivot.index,
                    y=pivot[brand],
                    mode='lines+markers',
                    name=brand,
                    line=dict(
                    shape='spline'
                    )
                )
            )
        fig.update_layout(
            title="Revenue Trends Per Brand",
            xaxis_title="Month",
            yaxis_title="Revenue (Rp ... M)",
            hovermode='x unified',
            height=500
        )
        return fig

    def total_revenue_per_month(self) :
        total_monthly = self.df.groupby('month_EN')['revenue'].sum().reindex(self.month_order)
        fig = go.Figure()
        fig.add_trace(
            go.Bar(
                x= total_monthly.index,
                y= total_monthly.values,
                marker=dict(color = '#0D98BA')
            )
        )
        fig.update_layout(
            title= "Total Revenue Per Month",
            xaxis_title="Month",
            yaxis_title= "Revenue (Rp ... M)",
            hovermode= "x unified"
        )
        return fig
    
    def total_revenue_by_region(self) : 
        by_region = self.df.groupby('region')['revenue'].sum().sort_values(ascending=True)/1_000_000
        def channel_dominan(region_name):
            sub = self.df[self.df['region'] == region_name]
            return sub.groupby('channel')['revenue'].sum().idxmax()
        bar_colors = [self.colors_channel.get(channel_dominan(r)) for r in by_region.index]
        fig = go.Figure()
        fig.add_trace(
            go.Bar(
                x= by_region.values,
                y= by_region.index,
                orientation='h',
                marker=dict(color=bar_colors),
                text=[f'Rp{v:.1f}jt' for v in by_region.values],
                textposition='outside',
                showlegend=False

            )
        )
        for channel, color in self.colors_channel.items() : 
            fig.add_trace(
                go.Bar(
                    x=[None],
                    y=[None],
                    marker=dict(color=color),
                    name= channel,
                    showlegend=True
                )
            )
        fig.update_layout(
            title="Total Revenue per Region",
            xaxis_title= "Revenue (Rp ... M)",
            yaxis_title= "Region"
        )
        return fig
    
    def top_5_region(self) : 
        top5_region = self.df.groupby('region')['revenue'].sum().nlargest(5).index
        pivot_rc = self.df[self.df['region'].isin(top5_region)].groupby(['region', 'channel'])['revenue'].sum().unstack(fill_value=0)
        pivot_rc = pivot_rc.loc[pivot_rc.sum(axis=1).sort_values().index]
        fig = go.Figure()
        for ch in pivot_rc.columns :
            fig.add_trace(
                go.Bar(
                    x=pivot_rc[ch],
                    y=pivot_rc.index,
                    orientation='h',
                    name=ch,
                    marker=dict(color=self.colors_channel.get(ch))
                )
            )
        fig.update_layout(
            title="Breakdown Top 5 Channel Per Region",
            xaxis_title="Revenue(Rp ... M)",
            yaxis_title="Region",
            barmode='stack'
        )
        return fig