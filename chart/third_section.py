import pandas as pd 
import numpy as np
import plotly.graph_objects as go 

class ThirdSection : 
    def __init__(self,df) : 
        self.df = df
        self.colors_channel = {
            'Tokopedia'     : '#EF4444',
            'Shopee'        : '#F97316',
            'Instagram'     : '#A855F7',
            'Website'       : '#22C55E',
            'Offline Store' : '#3B82F6',
        }
    
    def ScatterMarginDiscount (self) : 
        fig = go.Figure()
        for ch, grp in self.df.groupby('channel') : 
            fig.add_trace(
                go.Scatter(
                    x=grp['discount_pct'],
                    y=grp['margin_pct'],
                    mode='markers',
                    name=ch,
                    marker=dict(
                        size=7,
                        opacity=0.45,
                        color=self.colors_channel.get(ch)
                    )
                )
            )
        z = np.polyfit(
            self.df['discount_pct'],
            self.df['margin_pct'],
            1
        )
        p = np.poly1d(z)
        x_line = np.linspace(
            self.df['discount_pct'].min(),
            self.df['discount_pct'].max(),
            100
        )
        fig.add_trace(
            go.Scatter(
                x=x_line,
                y=p(x_line),
                mode='lines',
                name='Overall trend',
                line=dict(
                    dash='dash',
                    width=2,
                    color='#005F99'
                )
            )
        )
        corr = self.df['discount_pct'].corr(self.df['margin_pct'])
        fig.add_annotation(
            x=0.02,
            y=0.98,
            xref='paper',
            yref='paper',
            text=f'r = {corr:.3f}',
            showarrow=False,
            font=dict(
                size=13,
                color='#FBBF24'
            )
        )
        fig.add_hline(
            y=0,
            line_dash='dot',
            line_color='#EF4444',
            line_width=1
        )
        fig.update_layout(
            title='Discount vs Margin per Channel',
            height=500,
            xaxis_title='Discount (%)',
            yaxis_title='Profit Margin (%)',
            hovermode='closest'
            )

        return fig
    def margin_distribution_channel (self) :
        fig = go.Figure()
        channel_order = (self.df.groupby('channel')['margin_pct']
                         .median()
                         .sort_values()
                         .index
                         )
        for ch in channel_order : 
            fig.add_trace(
                go.Box(
                    y=self.df[self.df['channel']==ch]['margin_pct'],
                    name=ch,
                    marker_color=self.colors_channel.get(ch),
                    opacity=0.7
                )
            )
        fig.add_hline(
            y=self.df['margin_pct'].median(),
            line_dash='dash',
            line_color='#005F99',
            annotation_text='Global Median',
            annotation_position='top right'
        )
        fig.update_layout(
            title='Margin Distribution per Channel',
            height=500,
            xaxis_title="Channel",
            yaxis_title='Profit Margin (%)'
            )
        return fig